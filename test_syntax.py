import py_compile
import os

root = r'C:\D\18_trae\gsb_0309\MyChess'
errors = []

for dirpath, dirnames, filenames in os.walk(root):
    # Skip __pycache__ directories
    if '__pycache__' in dirpath:
        continue
    for fname in filenames:
        if fname.endswith('.py'):
            fpath = os.path.join(dirpath, fname)
            try:
                py_compile.compile(fpath, doraise=True)
                print(f'OK: {fpath}')
            except Exception as e:
                errors.append((fpath, str(e)))
                print(f'ERROR: {fpath} - {e}')

if errors:
    print(f'\n=== Total errors: {len(errors)} ===')
    for fpath, err in errors:
        print(f'  {fpath}: {err}')
else:
    print('\n=== All Python files compile successfully! ===')
