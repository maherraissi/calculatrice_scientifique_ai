import os
from pathlib import Path

def get_desktop():
    return Path(os.path.join(os.environ['USERPROFILE'], 'Desktop'))

def create_shortcut_vbs(target, shortcut_path):
    vbs = f'Set oWS = WScript.CreateObject("WScript.Shell")\n'
    vbs += f'Set oLink = oWS.CreateShortcut("{shortcut_path}")\n'
    vbs += f'oLink.TargetPath = "{target}"\n'
    vbs += 'oLink.Save\n'
    tmp = Path(__file__).parent / 'create_shortcut.vbs'
    tmp.write_text(vbs, encoding='utf-8')
    try:
        os.system(f'cscript //NoLogo "{tmp}"')
    finally:
        try:
            tmp.unlink()
        except Exception:
            pass

def create_shortcut():
    desktop = get_desktop()
    launcher = Path(__file__).parent / 'calculatrice_launcher.py'
    shortcut = desktop / 'Calculatrice.lnk'
    if not launcher.exists():
        print('Launcher not found:', launcher)
        return False
    
    vbs = 'Set ws = CreateObject("WScript.Shell")\n'
    vbs += f'Set lnk = ws.CreateShortcut("{shortcut}")\n'
    vbs += 'lnk.TargetPath = "python.exe"\n'
    vbs += f'lnk.Arguments = """{launcher}"""\n'
    vbs += f'lnk.WorkingDirectory = "{launcher.parent}"\n'
    vbs += 'lnk.Save\n'
    
    tmp = Path(__file__).parent / 'create_shortcut.vbs'
    tmp.write_text(vbs, encoding='utf-8')
    try:
        os.system(f'cscript //NoLogo "{tmp}"')
    finally:
        try:
            tmp.unlink()
        except Exception:
            pass
    print('Shortcut created at', shortcut)
    return True

if __name__ == '__main__':
    ok = create_shortcut()
    if not ok:
        print('Could not create shortcut. You can manually create one pointing to:', bat)
    else:
        print('Done.')
