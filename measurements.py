"""Run with Python and reportlab to rebuild the Letter-size field sheets."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor, white
import footprint as plan

c = Canvas("measurements.pdf", pagesize=(792,612), invariant=True)
c.setTitle("August's apartment | Measurement sheets")
ink, green, rust, grey, pale = map(HexColor, ['#192D2A','#145748','#A63C1A','#475956','#DCE5E2'])
def label(x,y,s,size=11,col=ink,bold=False,center=False):
    c.setFillColor(col)
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    (c.drawCentredString if center else c.drawString)(x,y,s)
def line(x,y,X,Y,col=grey,w=1):
    c.setStrokeColor(col)
    c.setLineWidth(w)
    c.line(x,y,X,Y)
def box(x,y,w,h,col):
    c.setFillColor(col)
    c.rect(x,y,w,h,fill=1,stroke=0)
def field(x,y,name,w=75,h=24):
    c.acroForm.textfield(name=name,tooltip=name+' (inches)',x=x,y=y,width=w,height=h,
                         borderWidth=.8,borderColor=grey,fillColor=white,textColor=ink,
                         fontSize=10 if w<50 else 12,maxlen=8,annotationFlags='print',forceBorder=True)
def start(n,title,sub):
    label(32,572,title,24,ink,True)
    label(566,575,"AUGUST'S APARTMENT     /     0%d   OF   03"%n,10,green,True)
    label(33,550,sub,11,grey)
    line(32,537,760,537,green,1.3)
def mark(x,y,n):
    c.setFillColor(rust)
    c.circle(x,y,9,fill=1,stroke=0)
    label(x,y-3.4,str(n),10,white,True,True)
def dimension(x,y,X,Y,n):
    dx,dy=(4,0) if x==X else (0,4)
    line(x,y,X,Y,rust,1.55)
    for a,b in [(x,y),(X,Y)]:
        line(a-dx,b-dy,a+dx,b+dy,rust,1.55)
    mark((x+X)/2,(y+Y)/2,n)

start(1,'Floor plan','Confirm each numbered span in inches. Measure between the finished faces at the two end ticks. Type in the boxes or print and write.')
def point(x,y):
    return 50+x*15,464-y*15
for x,y,w,h in plan.FIXTURES.values():
    box(*point(x,y+h),15*w,15*h,pale)
for x,y,w,h in plan.WALLS.values():
    box(*point(x,y+h),15*w,15*h,ink)
for poly in plan.WALL_POLYS:
    p=c.beginPath()
    p.moveTo(*point(*poly[0]))
    for v in poly[1:]: p.lineTo(*point(*v))
    p.close()
    c.drawPath(p,fill=1,stroke=0)
for x,y,X,Y in plan.WINDOWS:
    line(*point(x,y),*point(X,Y),HexColor('#438095'),2.5)
c.setDash(3,2)
for _,(x,y,X,Y) in plan.DOORS:
    line(*point(x,y),*point(X,Y),grey,1.4)
c.setDash()
line(*point(18.3,-.47),*point(24.2,-.47),green,2)
for x,y,s in [(5,4,'Bedroom'),(19.6,4.1,'Living'),(24.3,9,'Dining'),(16.7,11.9,'Kitchen'),
              (8.5,12.8,'Powder'),(10.2,15.25,'W/D'),(3.9,20.7,'Bath'),(21.9,19.5,'Entry'),
              (4,13.8,'Closet'),(21.25,-1,'Slider'),(6,-1,'Balcony'),(24.95,19.95,'Desk')]:
    label(*point(x,y),s,9,green,True,True)
for n,(x,y,X,Y,title,detail) in enumerate([
    (0,1,13.64,1,'Bedroom window wall','Side wall to divider, incl. wardrobe'),
    (13.83,1,26.09,1,'Living room window wall','Divider to near face of column'),
    (14.65,0,14.65,7.23,'Sofa wall','Glass to end of bedroom wall'),
    (24.2,-2.1,26.09,-2.1,'Wall beside slider','Slider frame to column'),
    (28.25,0,28.25,3.72,'Column depth','Living room glass to dining side'),
    (28.25,3.72,28.25,12.29,'Dining window','Column to coat closet'),
    (11.86,15.1,19.8,15.1,'Kitchen back wall','Inside corner to entry passage'),
    (12.95,10.71,12.95,16.05,'Kitchen return','Inside corner to end of side wall'),
    (23.91,17.9,27.51,17.9,'Desk nook width','Along back of closet to glass'),
    (26.69,16.92,26.69,21.5,'Desk nook depth','Closet back to short wall by glass'),
],1):
    dimension(*point(x,y),*point(X,Y),n)
    y=508-48*(n-1)
    mark(507,y-3,n)
    label(525,y,title,11,ink,True)
    label(525,y-15,detail,9.5,grey)
    field(687,y-15,title,73)
label(196,133,'Finishes',11,green,True)
label(315,133,'Width',10)
label(397,133,'Length',10)
for y,material in [(107,'Floor plank'),(76,'Bathroom tile')]:
    label(196,y-3,material)
    field(292,y-12,material+' width')
    field(374,y-12,material+' length')
line(484,49,484,521,pale)
label(38,35,'Use the plan to locate each span. Do not scale the drawing.',10,grey)
c.showPage()

def table(x,y,title,heads,rows):
    box(x,y-8,352,26,pale)
    label(x+6,y,title,11,green,True)
    width=min(85,198/len(heads))
    for i,h in enumerate(heads):
        label(x+352-width*(len(heads)-i-.5),y,h,9,ink,True,True)
    for j,r in enumerate(rows):
        yy=y-29-j*31
        label(x+5,yy-3,r,10.5)
        for i,h in enumerate(heads):
            field(x+354-width*(len(heads)-i),yy-12,title+' / '+r+' / '+h,width-4)
start(2,'Ceilings, bulkheads & doors','Use inches. Measure vertically from the finished floor. For the gap above a door, start at the top of the trim on the hall side.')
table(32,506,'Full ceiling',['Height'],['Living room','Dining window beyond bulkhead','Kitchen above track lights','Front entry','Bedroom','Main bathroom','Powder room'])
table(32,249,'Bulkheads',['Height','Depth','Length'],['Over kitchen cabinets','Hall by bedroom door','Dining nook','Living room by slider','Bedroom window','Bedroom closet hall'])
table(408,506,'Door openings',['Width','Height','Slab ht.','Gap'],['Front entry','Bedroom','Powder room','Main bathroom','Coat closet','Bedroom closet'])
label(412,287,'Measure inside the frame with the door open.',10,grey)
label(412,271,'Height goes to the top jamb. Slab ht. is the door panel alone.',10,grey)
label(412,255,'Gap ends at the ceiling or bulkhead. Enter 0 if they touch.',10,grey)
# Section through the hall
box(423,205,315,7,ink)
box(423,162,145,43,pale)
line(423,162,568,162,ink,1.5)
label(495,179,'Bulkhead',11,green,True,True)
line(423,59,738,59,ink,2)
box(460,59,74,81,grey)
box(466,59,62,75,white)
label(497,92,'Door',10,grey,False,True)
dimension(548,140,548,162,'A')
dimension(584,59,584,162,'B')
dimension(719,59,719,205,'C')
label(412,33,'A   Trim gap          B   Bulkhead height          C   Full ceiling',10,green,True)
label(34,33,'Height to underside. Depth across the drop. Length along it.',10,grey)
c.showPage()

start(3,'Windows, cabinetry & fixtures','Record inches. For curtains, face the glass and measure down to the floor at three points from the track or proposed mounting line.')
table(32,506,'Curtains',['Track L.','Left','Middle','Right'],['Bedroom','Living room','Dining nook','Desk nook'])
table(32,330,'Balcony slider',['Opening','Left','Right'],['Clear space'])
label(36,268,'Measure the clear opening and the space on each side for fabric.',10,grey)
table(32,230,'Kitchen',['Width','Height','Depth'],['Countertop','Upper cabinets','Fridge opening','Dishwasher opening','Range opening'])
table(408,506,'Bath & laundry',['Width','Depth'],['Main bathroom','Vanity','Tub (long side first)','Powder room','Sink wall width / basin depth','Washer / dryer stack'])
table(408,268,'Clearances',['Distance'],['Vanity edge to toilet','Laundry gap on left','Laundry gap on right','Laundry gap above','Bedroom corner projection','Column width at slider','Baseboard height'])

c.showPage()
c.save()
