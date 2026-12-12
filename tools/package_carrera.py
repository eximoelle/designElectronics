from pathlib import Path
import subprocess as sp, shutil,plistlib
def run(*a):sp.run(a,check=True)
root=Path(__file__).resolve().parents[1] / "build-carrera"
app=root/'designElectronics Carrera.app'
shutil.copytree(root/'designElectronics.app',app)
contents=app/'Contents'
file=contents/'Info.plist'
p=plistlib.loads(file.read_bytes())
p.update(CFBundleName=app.stem,CFBundleDisplayName=app.stem,CFBundleIdentifier='com.eximoelle.designElectronics.carrera')
for t in p['CFBundleDocumentTypes']:t['LSHandlerRank']='Alternate'
file.write_bytes(plistlib.dumps(p))
libs=contents/'Frameworks'
libs.mkdir()
def fix(f):
    opts=[]
    if f.parent==libs:opts+=['-id','@loader_path/'+f.name]
    for line in sp.check_output(['otool','-L',f],text=True).splitlines()[1:]:
        old=line.strip().split(' (')[0]
        if not old.startswith('/opt/homebrew/'):continue
        dst=libs/Path(old).name
        if not dst.exists():
            shutil.copyfile(old,dst)
            fix(dst)
        if dst!=f:opts+=['-change',old,'@executable_path/../Frameworks/'+dst.name]
    run('install_name_tool',*opts,f)
    if f.parent==libs:run('codesign','--force','--sign','-',f)
fix(contents/'MacOS/designElectronics')
run('codesign','--force','--sign','-',app)
run('codesign','--verify','--deep','--strict',app)
