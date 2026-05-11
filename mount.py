# Simple support to mount sensor module onto outlet plate.
#  X shaped frame with mounting points on end of each leg.
# For sensor module with mount
# holes 43.5mm apart in x direction and 66.5 mm in y direction
# Simple version with no flange. Hot glue to secure pcb.
# Earlier v1 printing needs support material for winged flange.
# but post is probably too small to make it work.

# Open GUI interface and copy/paste to python console
# or
#   FreeCAD  --run  mount.py
# or with flatpak (see  https://wiki.freecad.org/index.php?title=Flatpak )
#   /usr/bin/flatpak --branch=stable --arch=x86_64 run --command=FreeCADCmd org.freecad.FreeCAD -c <mount.py

# The mount.stl output file goes to ./mount.stl  
# which will be ~/mount.stl if run in freecad started from the desktop menu.

# with GUI add
#import PartDesignGui, MeshPartGui

import Part, Mesh, MeshPart
import math

########################################################
############### construction parameters ################
########################################################

V = FreeCAD.Vector
ORIGIN   = V(0.0,   0.0, 0.0)    
DR = V(0,0,1)  # default direction specifying parts

#####  parameters In mm, 

Width             = 43.5   # hole centers
Length            = 66.5   # hole centers
FrameWidth        = 3.5 
FrameHeight       = 3.5 
PostLowerDia      = 3.5
PostUpperDia      = 1.9    #pcb drill is 2.2, but then plated 
PostLowerHeight   = FrameHeight + 5.0   
PostUpperHeight   = FrameHeight + 5.0 + 4.0 

#####  dimension check   #####

#print("tag thickness (mm)", Thickness)
#
#if not (0.0 < Thickness )  : complain0A    # 


#######################################
######       function             #####
#######################################

def mk_post(center, direction = DR, origin = ORIGIN ):
   ''' 
   make  mount post at center in direction
   e.g.
   post = mk_post_v0(V(0, 0, 0)])
   Result is a single mounting post.  
   Simple vrsion with no flange 
   '''
   
   postA = Part.makeCylinder(  #lower
         PostLowerDia/2.0,
         PostLowerHeight,   
         center,   #pnt
         DR    #direction
         )
   postB = Part.makeCylinder(  #upper
         PostUpperDia/2.0,
         PostUpperHeight,  
         center,    #pnt
         DR     #direction
         )
   #Part.show(postB)
   
   post = postA.fuse([postB])
   #Part.show(post)
   
   return(post)

# post1 = mk_post(center1)
# Part.show(post1)

def mk_X(center, direction = DR, origin = ORIGIN ):
   ''' 
   make  cross peices
   e.g.
   post = mk_X(V(0, 0, 0)])
   '''

   diagional = (Length**2 + Width**2)**0.5
   
   #dr = math.degrees(math.sin(Width/Length))    #34.862951896923214
   #dr = math.degrees(math.sin(Width/diagional)) #29.821595155477542
   dr = 33.2   # adjusted manually. There is something I do not understand about rotate.
   
   return(cross)

# Part.show(cross)



#######################################
######     construction           #####
#######################################

ORIGIN0 = ORIGIN
#displacements = [V(0, 0, 0)]    # just one on plate for prototype
displacements = [V(0, 0, 0), V(0, 50, 0), ]
mounts = []

for d in displacements :
   center1 = ORIGIN 
   center2 = ORIGIN + V(0.0,     Width, 0.0)
   center3 = ORIGIN + V(Length,  Width, 0.0)
   center4 = ORIGIN + V(Length,   0.0,  0.0)
   
   cross1 = Part.makeBox(         
      diagional,     
      FrameHeight,
      FrameWidth,
      ORIGIN, 
      DR   
   ) 
   z = Part.show(cross1)
   
   cross2 = cross1.copy()

   z = cross1.Placement.Base = center1 - V(0.0, FrameWidth/2.0,  0.0)
   z = cross2.Placement.Base = center2 - V(0.0, FrameWidth/2.0,  0.0)
   
   z = cross1.rotate(center1, DR,  dr)
   z = cross2.rotate(center2, DR, -dr)
       
  
   z = Part.show(cross2)
   
   mount = cross1.fuse(cross2)
   
   for c in [center1, center2, center3, center4] :
      p = mk_post(c)
      mount = mount.fuse(p)
   
   #Part.show(mount)
   
   mounts.append(mount)

z = Part.Shape()
for m in  mounts:
   z = z.fuse(m)

#Part.show(mounts)
#Part.show(mounts[0])
#Part.show(mounts[1])
#Part.show(mounts[2])

#######################################
#####  Mesh
#######################################
outfile = "./" + "mounts.stl"  #in ~ if kicad opened from menu
mounts.exportStl(outfile) 
z.exportStl(outfile) 

#######################################
#####  
#######################################

print("done")

print("Now to generate gcode do")
#print("slic3r " + outfile)  This does not work well. It does not seem to use defaults set for printer.
print("start  slic3r ")
print("   and open file " + outfile)
print("or examine with ")
print("meshlab " + outfile + " & ")
