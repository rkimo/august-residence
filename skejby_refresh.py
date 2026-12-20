from pathlib import Path
base=Path(__file__).resolve().parent
for source in ('skejby_views.py','sofa_studies.py'):
 exec((base/source).read_text(), {'__file__':str(base/source),'__name__':'__main__'})
