# Simple support to mount sensor module into outlet box.
# Blank outlet cover plate can be removed without removing the module.
# Module mounting points on ends of legs attached to plate that screws
# to the outlet box, with holes for the cover plate to also srew to the box.
# For sensor module with mount
# holes 43.5mm apart in x direction and 66.5 mm in y direction
# Simple version with no flange. Use hot glue to secure pcb.

# Open GUI interface and copy/paste to python console
# or
#   FreeCAD  --run  mount.py
# or with flatpak (see  https://wiki.freecad.org/index.php?title=Flatpak )
#   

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

ScrewCenters       = 83.2  # These are used. Distance between mount screw (bolts) centers
ScrewDia           =  4.5  # hole dia for mount screw
ScrewOvalWidth     =  8.5  # hole oval width for mount screw

CoverScrewCenters  = 97.0  # These holes would only be used by a non-blank cover.
#                            Distance between cover screw (bolts) centers.

CoverScrewDia      =  2.5  # hole for cover screw
PlateWidth         = 18.0  
PlateLength        = CoverScrewCenters  + 6.0

Width             = 43.5   # hole centers
Length            = 66.5   # hole centers
FrameWidth        = 3.5    # arm width
FrameHeight       = 1.5   # (Thickness) small enough so cover plate is tight to wall
PostLowerDia      = 3.5
PostUpperDia      = 1.9    #pcb drill is 2.2, but then plated 
PostLowerHeight   = FrameHeight + 4.0   
PostUpperHeight   = FrameHeight + 4.0 + 3.0 

#####  calculated constants   #####

center1 = ORIGIN 
center2 = ORIGIN + V(0.0,     Width, 0.0)
center3 = ORIGIN + V(Length,  Width, 0.0)
center4 = ORIGIN + V(Length,   0.0,  0.0)

PlateOrigin = ORIGIN + V(
               (Length - PlateLength)/2.0,     
               (Width - PlateWidth)/2.0, 
               0.0)

ScrewInset       = (PlateLength - ScrewCenters)/2.0
ScrewOvalCenters = ScrewOvalWidth - ScrewDia

CoverScrewInset  = (PlateLength - CoverScrewCenters)/2.0

#####  dimension check   #####

#print("tag thickness (mm)", Thickness)
#
#if not (0.0 < Thickness )  : complain0A    # 

#######################################
######       function             #####
#######################################
def mk_plate():
   ''' 
   make  plate to attach to electric box, with screw holes for cover plate.
   '''
   plate = Part.makeBox(         
      PlateLength,     
      PlateWidth,
      FrameHeight,
      PlateOrigin, 
      DR   
   ) 
   
   ScrewHole1a = Part.makeCylinder( 
         ScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(ScrewInset, (PlateWidth/2.0) - (ScrewOvalCenters/2.0), 0),
         DR     #direction
   )
   ScrewHole1b = Part.makeCylinder( 
         ScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(ScrewInset, (PlateWidth/2.0) + (ScrewOvalCenters/2.0), 0),
         DR     #direction
   )
   ScrewHole1c = Part.makeBox( 
         ScrewDia,
         ScrewOvalCenters,
         FrameHeight,  
         PlateOrigin + V(ScrewInset - (ScrewDia/2.0), 
                        (PlateWidth/2.0) - (ScrewOvalCenters/2.0), 
                        0),
         DR     #direction
   )
   #z = Part.show(ScrewHole1a)
   #z = Part.show(ScrewHole1b)
   #z = Part.show(ScrewHole1c)
   ScrewHole2a = Part.makeCylinder( 
         ScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(PlateLength - ScrewInset, (PlateWidth/2.0) - (ScrewOvalCenters/2.0), 0),
         DR     #direction
   )
   ScrewHole2b = Part.makeCylinder( 
         ScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(PlateLength - ScrewInset, (PlateWidth/2.0) + (ScrewOvalCenters/2.0), 0),
         DR     #direction
   )
   ScrewHole2c = Part.makeBox( 
         ScrewDia,
         ScrewOvalCenters,
         FrameHeight,  
         PlateOrigin + V(PlateLength - ScrewInset - (ScrewDia/2.0),
                         (PlateWidth/2.0) - (ScrewOvalCenters/2.0), 
                         0),
         DR     #direction
   )
   #z = Part.show(ScrewHole2a)
   #z = Part.show(ScrewHole2b)
   #z = Part.show(ScrewHole2c)
   
   CoverScrewHole1 = Part.makeCylinder( 
         CoverScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(CoverScrewInset, PlateWidth/2.0, 0),
         DR     #direction
   )
   #z = Part.show(CoverScrewHole1)
   CoverScrewHole2 = Part.makeCylinder( 
         CoverScrewDia/2.0,
         FrameHeight,  
         PlateOrigin + V(PlateLength - CoverScrewInset, PlateWidth/2.0, 0),
         DR     #direction
   )
   #z = Part.show(CoverScrewHole2)
   
   plate = plate.cut([ScrewHole1a, ScrewHole1b, ScrewHole1c, 
                      ScrewHole2a, ScrewHole2b, ScrewHole2c,
                      CoverScrewHole1, 
                      CoverScrewHole2])
   #z = Part.show(plate)
   return(plate)

# plate = mk_plate()
# Part.show(plate)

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

def mk_X_arms():
   ''' 
   make  cross pieces
   e.g.
   arms = mk_X_arms()
   '''
   diagional = (Length**2 + Width**2)**0.5
   
   #dr = math.degrees(math.sin(Width/Length))    #34.862951896923214
   #dr = math.degrees(math.sin(Width/diagional)) #29.821595155477542
   dr = 33.2   # adjusted manually. There is something I do not understand about rotate.
   
   cross1 = Part.makeBox(         
      diagional,     
      FrameWidth,
      FrameHeight,
      ORIGIN, 
      DR   
   ) 
   #z = Part.show(cross1)
   
   cross2 = cross1.copy()
   
   z = cross1.Placement.Base = center1 - V(0.0, FrameWidth/2.0,  0.0)
   z = cross2.Placement.Base = center2 - V(0.0, FrameWidth/2.0,  0.0)
   
   z = cross1.rotate(center1, DR,  dr)
   z = cross2.rotate(center2, DR, -dr)
   #z = Part.show(cross2)
   cross = cross1.fuse(cross2)
   return(cross)

# Part.show(cross)


def mk_cross_arms():
   ''' 
   make  cross pieces
   e.g.
   cross = mk_cross_arms()
   '''
   
   cross1 = Part.makeBox(         
      FrameWidth,
      Width,     
      FrameHeight,
      ORIGIN, 
      DR   
   ) 
   #z = Part.show(cross1)
   
   cross2 = cross1.copy()
   
   z = cross1.Placement.Base = center1 - V(FrameWidth/2.0, 0.0,  0.0)
   z = cross2.Placement.Base = center1 - V((FrameWidth/2.0) - Length , 0.0,  0.0)
   
#   z = cross1.rotate(center1, DR,  dr)
#   z = cross2.rotate(center2, DR, -dr)
   #z = Part.show(cross2)
   cross = cross1.fuse(cross2)
   return(cross)

# Part.show(cross)

#######################################
######     construction           #####
#######################################

mount = mk_cross_arms()

for c in [center1, center2, center3, center4] :
   p = mk_post(c)
   mount = mount.fuse(p)

#Part.show(mount)

plate = mk_plate()
mount = mount.fuse(plate)
#Part.show(mount)

#displacements = [V(0, 0, 0)]    # just one on plate for prototype
#displacements = [V(0, 0, 0), V(0, 50, 0), ]
displacements = [V(0, 0, 0), V(33, 35, 0), V(0, 70, 0),  V(33, 105, 0), ]

#displacements = [V(0, 0, 0), V(40, 40, 0), V(0, 80, 0),  V(40, 120, 0), V(0, 160, 0), ]

#displacements = [V(0, 0, 0),  V(40, 40, 0),  V(80, 0, 0),
#                 V(0, 80, 0), V(40, 120, 0), V(80, 80, 0),
#                 V(0, 160, 0),               V(80, 160, 0),]
#displacements = [V(0, 0, 0),  V(40, 40, 0),  V(80, 0, 0),  V(120, 40, 0),
#                 V(0, 80, 0), V(40, 120, 0), V(80, 80, 0), V(120, 120, 0),
#                 V(0, 160, 0),               V(80, 160, 0),]

mounts = []

for d in displacements :
   m = mount.copy()
   m = m.translate(d)
   mounts.append(m)

#Part.show(mounts[0])
#Part.show(mounts[1])
#Part.show(mounts[2])
#for m in  mounts: Part.show(m)

all = mounts[0].fuse(mounts)

#Part.show(all)

#######################################
#####  Mesh
#######################################
outfile = "./" + "mounts.stl"  #in ~ if kicad opened from menu
#outfile = "/home/.../mounts.stl"  #some freecad versions seem to need full path
#mounts.exportStl(outfile) 
all.exportStl(outfile) 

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
