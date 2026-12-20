from pathlib import Path
import sys
sys.argv += ['finish','draft','only','Bedroom','Window detail','Closet passage','Bedroom to bath','Passage reference']
exec(Path(__file__).with_name('apartment.py').read_text())
