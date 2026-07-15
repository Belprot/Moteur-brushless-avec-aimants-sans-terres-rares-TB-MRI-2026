#! Flux2D 2018.0
import sys
import os
import math
from Flux import *

# Get Flux version, to import the corresponding Excel modul:
#     12.3 => jxl  /  2018.0 => poi  moduls
from cad.core.kernel import KernelCommon
Flux_version = float(KernelCommon.getCurrentApplication().getVersion(None))  # 12.3 or 2018.0 (float)
print "\nFlux version: " + str(Flux_version)
if Flux_version>=2018:
    # from cad.core.kernel.components import ExcelExportFacade
    from java.io import FileOutputStream
    from org.apache.poi.hssf.util import HSSFColor
    from org.apache.poi.ss.util import CellRangeAddressList
    from org.apache.poi.ss.usermodel import DataValidation
    from org.apache.poi.ss.usermodel import FillPatternType
    from org.apache.poi.ss.usermodel import BorderStyle
    from org.apache.poi.hssf.usermodel import DVConstraint
    from org.apache.poi.hssf.usermodel import HSSFDataValidation
    from org.apache.poi.hssf.usermodel import HSSFWorkbook
    from org.apache.poi.hssf.usermodel import HSSFFont
    from org.apache.poi.hssf.usermodel import HSSFCellStyle
else:
    print "\n*** For Flux versions older than 2018.0 only .txt export is available. \n"

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#           init / may be changed if needed             >
#           ===============================             >
debugging = 0                        # 1: with prints / 0: without prints
overwrite_xls_file = debugging       # 1: overwrite the existing result file / 0: error message if existing file
batch_mode = 0 if debugging else 1   # debug = 0, release = 1

eps = GeomMeshOptions[1].geomRelativeEpsilon  # coordinate diff tolerence in 'mm'
eps_ang_deg = 0.1       # sector angle tolerance in degrees
eps_ang_rad = eps_ang_deg*math.pi/180.0
#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
print "\n\n****************************************"
print "* Geometric requirements for the correct execution of the 'CreateFluxMotorOuterSlot' macro:"
print "*   - the sector must be a complete ring section (no slits, neither at the inner and outer arcs, nor at the two straight sides)"
print "*   - aperture angle of the sector must be 180/n (with 'n' = integer, n must be calculated according to the future winding)"
print "*     (The sector may be created with the 'SketchMotorSector.PFM' macro.)"
print "*   - there are 4 mandatory regions: yoke, tooth, tooth-foot and coil:"
print "*       - yoke: mainly at the outer arc (next to the future housing)"
print "*       - tooth-foot: at the external side, next to the airgap"
print "*       - tooth: at the external side, in the middle (between tooth-foot and yoke)"
print "*       - coil: for assymetrical slot: 4 coil faces are required "
print "*               for  symmetrical slot: 1 or 2 coil faces required; if 1 face is given then the macro will cut this face into two identical areas"
print "*     All the other (not selected) faces will be assigned to 'Hole' region."
print "********************"

# User messages:
dict_msg = {
 1 : "Error: this Excel file name is already used by another file in this folder. Choose another name.",
 2 : "Error: the aperture angle of the part (%s) is incorrect.\nIt must be defined as following: 180/n (with 'n' = integer)",
 5 : "Error: all the coordinate systems must have the same type (all Cylindrical or all Cartesian).",
 7 : "Error: the Face[%s] can not be in two face-lists at the same time.",

 8 : "Error: incorrect sector border line at the Point[%s].",
 9 : "Error: the Line[%s] on the sector border must be an arc, centered on point (0,0).",
10 : "The sector is not correct: missing point on a sector corner (%s), or point existing out of the detected sector.",
11 : "Error: at the sector sides only segments are accepted (the arc Line[%s] is incorrect).",
12 : "Error: the sector border between Point[%s] and Point[%s] must be made of one single arc.",
13 : "The Line[%s] is not correct. The sector border arcs must be centered on point (0,0).",
16 : "Assymmetrical slot must have 4 Coil conductor faces.",
17 : "Error in the algorithm dividing the coil conductor into two faces. Please divide it manually into two faces.",
18 : "In symmetrical not tooth-winded slots, each coil face must have a common line with the symmetry axis.",
19 : "Coil symmetry axis must be made of one single segment.",
20 : "In symmetrical slots the number of the coil faces must be 1 or 2.",
21 : "In asymmetrical slots the number of the coil faces must be 4.",
22 : "In asymmetrical slots the number of the tooth faces and tooth-foot faces must be at least 2.",
23 : "In symmetrical tooth winded slots the number of the coil faces must be 2.",
24 : "The Line[%s] does not belong to any face.",
25 : "One single arc must delimit the external border of the sector.",
26 : "All the parameter values (HS,WS,HO,WO,WT) must be > 0.",
27 : "Symmetrical tooth-winded slot: Unable to detect 2 intercoil faces. \nTo be detected as an intercoil face, a face must not be assigned in nature face-list, \nmust have a common line with a coil face, and a line on the symmetry axis. \nThe two intercoil faces must have a common line.",
28 : "Assymetrical tooth-winded slot: Unable to detect 2 intercoil faces.\nTo be detected as an intercoil face, a face must not be assigned in nature face-list, \nmust have common lines with two coil faces. The two intercoil faces must have a common line.",
29 : "Symmetrical coil: the two coil faces must have a common line.",
30 : "Asymmetrical not tooth-winded coil: each coil face must have two neighboring coil faces (have a common line with each)",
31 : "Tooth-winded symmetrical slot: the coil faces must have no line on the symmetry axis.",
32 : "Each coil face must have one neighboring coil face (a common line must separate the faces)",
33 : "Symmetrical not tooth-winded coil: each coil face must have a line on the symmetry axis.",

50 : "The project contains 'LigneCurve' (CAD) lines.\nPlease, convert them into multi-segments by using the macro function 'BasicSectorExtractor.PFM'",
60 : "If the region assignments do not meet your needs, please modify the values of the 'Face location / Nature' combo in the resulting Excel file!",
70 : "WARNING: The face %s is too small, could not be identified and assigned to any region.\n",
}




# global variables:
used_coord_sys_names = ['XY1'] # names not to be reused (each used coord.sys name will be added, 'XY1' is refused by PartFactory)

CoordSys[ALL] # to get CoordSys[n] fields (.name, etc...)


########################################################################
# class UserException
########################################################################
class UserException(Exception):
    """
    Class for user exception
    """

    def __init__(self, message=""):
        self.message = "\n*** " + message + "\n"
        print self.message

    def __str__(self):
        if not self.message:
            return "Error"
        else :
            return str(self.message)

########################################################################
# class ResultFile
########################################################################
class ResultFile:
    """
    Class of result file (txt or xls)
    """
    def __init__(self, filename):
        # All the part regions
        self.list_regions = ["Coil conductor","Tooth","Tooth foot","Yoke",
                             "Insulating wedge","Fluid area","Fluid intercoil","Insulator intercoil","Hole","Slit",
                             "Cooling hole","Mechanical device","Ferromagnetic wedge"]


########################################################################
# ... end of class ResultFile definition
########################################################################


########################################################################
# class ResultFileTxt
########################################################################
class ResultFileTxt(ResultFile):
    """
    Class of result file txt
    """
    def __init__(self, filename):
        ResultFile.__init__(self, filename)
        self.resfile = open(filename,"w")

    # Write one line
    # params is_bold,cell_colors not used
    def write(self,txt,is_bold=0,cell_colors=[],combo=None):
        self.resfile.write(txt)

    # Close the file (write the Workbook before closing)
    def close(self):
        self.resfile.close()

########################################################################
# ... end of class ResultFileTxt definition
########################################################################


########################################################################
# class ResultFileExcelPoi
########################################################################
class ResultFileExcelPoi(ResultFile):
    """
    Class of result file Excel with org.apache.poi package
    """
    def __init__(self, filename):
        ResultFile.__init__(self,filename)

        # open xls file
        self.resfile = FileOutputStream(filename)
        self.wb = HSSFWorkbook()
        # create sheet
        self.sheet1 = self.wb.createSheet("Slot")
        self.row_counter = 0

        # dictionnaire of CellStyles {'boldORnormal_colorindex' : CellStyle}
        self.dict_cellStyles = {}

        # For the region combo boxes:
        #   data validation constraint for region combo box data
        self.dvConstraint = DVConstraint.createExplicitListConstraint(self.list_regions)


    # Set cell style (store the styles in the dict 'self.dict_cellStyles', create or get if exists)
    # param: cell: Workbook cell destination
    #        is_bold: 1=bold, 0=normal
    #        color: color index (int)
    def setCellStyle(self,cell,is_bold=0,color=0):
        try:
            style_name = "bold_" if is_bold else "normal_"
            style_name += str(color)
            #debugPrint("style_name : "+style_name)
            if style_name not in self.dict_cellStyles.keys():
                # create new style
                style = self.wb.createCellStyle()
                #   font
                s_font = self.wb.createFont()
                if is_bold:
                    s_font.setBold(True)
                style.setFont(s_font)
                #   fill color (if defined)
                if color:
                    style.setFillForegroundColor(color)
                    style.setFillPattern(FillPatternType.SOLID_FOREGROUND)
                    #   borders
                    style.setBorderTop(BorderStyle.THIN)
                    style.setBorderBottom(BorderStyle.THIN)
                    style.setBorderLeft(BorderStyle.THIN)
                    style.setBorderRight(BorderStyle.THIN)
                # add new style to dictionnaire
                self.dict_cellStyles[style_name] = style
                debugPrint("*** dict_cellStyles: "+str(self.dict_cellStyles.keys()))

            # existing style => get from dictionnaire
            style = self.dict_cellStyles[style_name]
            # set style
            cell.setCellStyle(style)
        except:
            print "error!"+str(sys.exc_info())
        return cell


    # Create a combo box with the regions at the cell at 'row' and 'col'
    def setRegionCombo(self,row,col):

        addressList = CellRangeAddressList(row,row,col,col)
        dataValidation = HSSFDataValidation(addressList,self.dvConstraint)
        dataValidation.setSuppressDropDownArrow(False)
        self.sheet1.addValidationData(dataValidation)


    # Write a row into the workbook.
    # param:  is_bold: all the cells or none, for one row
    #         cell_colors: eg: ["ORANGE","GREEN","ORANGE"] or ["YELLOW"]
    #                          the last color fills till the end of the row,
    #                             eg: ["ORANGE","GREEN"] : one orange cell, all the others are green
    #                                 ["GREEN"] all the cells are green in this row
    #         combo: add combo box (for regions) to the "Face location/Nature" cells
    def write(self,txt,is_bold=0,cell_colors=[],combo=None):

        # Get HSSFColor index from color name "ORANGE"/"YELLOW"/"GREEN"
        def getCellColor(index,colors_array):
            color = HSSFColor.HSSFColorPredefined.WHITE.getIndex()
            if colors_array:
                color = colors_array[-1] if index >= len(colors_array) else colors_array[index]
                if color.startswith("O"): color = HSSFColor.HSSFColorPredefined.GOLD.getIndex()
                elif color.startswith("Y"): color = HSSFColor.HSSFColorPredefined.YELLOW.getIndex()
                elif color.startswith("G"): color = HSSFColor.HSSFColorPredefined.LIGHT_GREEN.getIndex()
            return color

        # Write one line
        if txt.startswith('\n'):
            self.row_counter += 1
            txt = txt[1:]
        row = self.sheet1.createRow(self.row_counter) # row
        data = txt.split("\t") # ['word1','word2',...]  one string per cells
        cell_counter = 0
        for d in data: # d: one cell content (eg: "Structural data")

            # For the region combo boxes if cell==region => put combo in the 5th column
            if d.strip() in self.list_regions:
                self.setRegionCombo(self.row_counter,5)

            # Color + style + value
            color = getCellColor(cell_counter,cell_colors)
            cell_counter += 1
            cell = row.createCell(cell_counter)
            cell = self.setCellStyle(cell,is_bold,color)
            cell.setCellValue(d)
        self.row_counter += 1

    # Close the file (write the Workbook before closing)
    def close(self):
        # Adjustment of the columns width before closing
        for i in range(12): # from A to L columns
            self.sheet1.autoSizeColumn(i)


        # write 'wb' Workbook
        self.wb.write(self.resfile)
        self.resfile.close()

########################################################################
# ... end of class ResultFileExcel definition
########################################################################





########################################################################
# If global variable "debugging" = 1  then print the text.
def debugPrint(text):
    if debugging: print text



########################################################################
# Get the coefficients of a line or a CoordSys
# Param: item: instance of Line or CoordSys
def getCoeff(item):
    try:
        Session.current.supervisor.setSilentMode(1)
        advanceMode() # on >>>

        if "CoordSys" in item.getType():
            res = item.COEF
        else:
            res = item.coefficients
    finally:
        advanceMode() # <<< off
        Session.current.supervisor.setSilentMode(0)
    return res

########################################################################
# Check file extinsion, if missing => add '.xls' (or '.txt' if executed in old Flux version)
def checkFileExt(res_file_name):
    if Flux_version < 2018: # old Flux version => only txt export available
        if not (res_file_name.lower().endswith('.txt')):
            res_file_name += ".txt"
    else: # par def: export in xls file
        if not (res_file_name.lower().endswith('.xls') or res_file_name.lower().endswith('.txt')):
            res_file_name += ".xls"
    return res_file_name

########################################################################
# Check if existing file => exception (except of setting: overwrite_xls_file = True)
def checkExistingResultFile(res_file_name):
    debugPrint("*** checkExistingResultFile : "+res_file_name)
    global overwrite_xls_file
    if overwrite_xls_file:
        return

    if os.path.exists(res_file_name):
        raise UserException(dict_msg[1])

########################################################################
# Create the output result file (Txt or Excel)
def createResultFile(res_file_name):
    # file extension (file type)
    fileext = res_file_name[res_file_name.rfind(".")+1:].lower()
    # open
    if fileext == "txt":
            outfile = ResultFileTxt(res_file_name)
    elif fileext == "xls":
            outfile = ResultFileExcelPoi(res_file_name)
    return outfile


########################################################################
# Get the arc center x,y and normal
# Parameter: arc: Flux line
def getArcCenterAndNormal(arc):
    debugPrint("*** getArcCenterAndNormal : Line["+str(arc)+"]")
    coeffs = getCoeff(arc)
    xcenter,ycenter = coeffs[1]*1000,coeffs[2]*1000 # m => mm
    normal = coeffs[8]
    return xcenter,ycenter,normal

########################################################################
# Retourne the segments (Flux LineSegment instances) with y=0 points
def getAxisLines():
    axis_lines = []
    for lin in LineSegment[ALL]:
        ext1,ext2 = lin.extrema[0], lin.extrema[1]
        y1,y2 = ext1.globalCoordinates[1]*1000, ext2.globalCoordinates[1]*1000
        if abs(y1)<eps and abs(y2)<eps:
            axis_lines.append(lin)
    return axis_lines

########################################################################
# Retourne the list of lines (Flux instances) for a list of Flux faces
#   eg:  [LineSegment[1], LineSegment[7], LineSegment[14], LineSegment[21]]
def getLinesOfFaces(faces):
    str_faces = "" # create the list of face-numbers
    for f in faces:
        str_faces += str(f)+","
    exec("lines_list = Line.selectByRelation(formule='inv.Face.edge',entities=Face["+str_faces+"])")
    return lines_list

########################################################################
# Retourne the list of faces (Flux instances) for a list of lines
def getFacesOfLines(line_list):
    str_lines = ""
    for lin in line_list:
        str_lines += str(lin)+","
    exec("faces_list=Face.selectByRelation(formule='Face.edge',entities=Line["+str_lines+"])")
    return faces_list

########################################################################
# Test if the face has a line on the x axis (y=0)
def isFaceOnAxis(face):
    lines = Line.selectByRelation(formule='inv.Face.edge',entities=Face[int(str(face))])
    for lin in lines:
        ext1,ext2 = lin.extrema[0], lin.extrema[1]
        y1,y2 = ext1.globalCoordinates[1]*1000, ext2.globalCoordinates[1]*1000
        if abs(y1)<eps and abs(y2)<eps:
            return True
    return False

########################################################################
# Test if two face have a common line
def haveCommonLine(face1,face2):
    lines1 = Line.selectByRelation(formule='inv.Face.edge',entities=Face[int(str(face1))])
    lines2 = Line.selectByRelation(formule='inv.Face.edge',entities=Face[int(str(face2))])
    for lin in lines1:
        if lin in lines2:
            return lin
    return None

########################################################################
# Get the united center point of a list of faces
def getCenter(faces):
    str_faces = ""
    for f in faces:
       str_faces += str(f)+','
    exec("points = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=Face["+str_faces+"])")
    nb = len(points)
    x = y = 0
    for p in points:
        x = x+p.globalCoordinates[0]*1000
        y = y+p.globalCoordinates[1]*1000
    return x/nb, y/nb

########################################################################
# Get the angle of a point (Flux instance) in radians
def getPointAngle(p):
    x,y = p.globalCoordinates[0]*1000, p.globalCoordinates[1]*1000
    return atan2(y,x)

########################################################################
# Each line must used by at least on face
def checkGeometricalRules():
    debugPrint("*** checkGeometricalRules ")

    # Each line must used by at least on face
    for lin in Line[ALL]:
        f=Face.selectByRelation(formule='Face.edge',entities=Line[int(str(lin))])
        if len(f)==0:
            # "The Line[%s] does not belong to any face."
            raise UserException(dict_msg[24] % str(lin))

########################################################################
# Check the macro (list) parameters + propagated instances
# Parameter: faces_yoke,faces_coil,faces_tooth,faces_tfoot: lists of yoke and coil faces
#            is_sym,is_toothwind: Boolean for symmetry and tooth-winding
#            hs,ws,ho,wo,wt: mandatory parameter values
def checkSlotParameters(faces_yoke,faces_coil,faces_tooth,faces_tfoot,is_sym,is_toothwind,hs,ws,ho,wo,wt):
    # check : in the 4 lists the items must be unique (a face must not be in two lists)
    all_faces = []
    for f in faces_yoke+faces_coil+faces_tooth+faces_tfoot:
        if not f in all_faces:
            all_faces.append(f)
        else:
            # exception: "Error: the Face[%s] can not be in two face-lists at the same time."
            raise UserException(dict_msg[7] % str(f))

    # HS,WS,HO,WO,WT values must be > 0
    if hs<eps or ws<eps or ho<eps or wo<eps or wt<eps :
        # "All the parameter values (HS,WS,HO,WO,WT) must be > 0."
        raise UserException(dict_msg[26])


    ########################################################################
    def checkStandardSymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot):
        if len(faces_coil) not in [1,2]:
            # "In symmetrical slots the number of the coil faces must be 1 or 2."
            raise UserException(dict_msg[20])

        for f in faces_coil:
            if not isFaceOnAxis(f):
                # "Symmetrical coil: each coil face must be next to the axis of the symmetry."
                raise UserException(dict_msg[33])

        if len(faces_coil)==2:
            if not haveCommonLine(faces_coil[0],faces_coil[1]):
                # "Symmetrical coil: the two coil faces must have a common line."
                raise UserException(dict_msg[29])

    ########################################################################
    def checkStandardAsymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot):
        if len(faces_coil) != 4:
            # "In asymmetrical slots the number of the coil faces must be 4."
            raise UserException(dict_msg[21])
        if len(faces_tooth)<2 or len(faces_tfoot)<2:
            # "In asymmetrical slots the number of the tooth faces and tooth-foot faces must be at least 2."
            raise UserException(dict_msg[22])

        for f1 in faces_coil:
            counter = 0
            for f2 in faces_coil:
                if f1!=f2 and haveCommonLine(f1,f2):
                    counter +=1
            if counter<2:
                # "Asymmetrical coil: each coil face must have two neighboring coil faces."
                raise UserException(dict_msg[30])

    ########################################################################
    def checkToothwindedSymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot):
        if len(faces_coil)!=2:
            # "In symmetrical toothed winding slots the number of the coil faces must be 2."
            raise UserException(dict_msg[23])

        if not haveCommonLine(faces_coil[0],faces_coil[1]):
            # "Symmetrical coil: the two coil faces must have a common line."
            raise UserException(dict_msg[29])

        for f in faces_coil:
            if isFaceOnAxis(f):
                # "Tooth-winded slot: the coil faces must not have lines on the axis of the symmetry."
                raise UserException(dict_msg[31])

    ########################################################################
    def checkToothwindedAsymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot):
        if len(faces_coil) != 4:
            # "In asymmetrical slots the number of the coil faces must be 4."
            raise UserException(dict_msg[21])

        if len(faces_tooth)<2 or len(faces_tfoot)<2:
            # "In asymmetrical slots the number of the tooth faces and tooth-foot faces must be at least 2."
            raise UserException(dict_msg[22])

        if haveCommonLine(faces_coil[0],faces_coil[1]):
            if not haveCommonLine(faces_coil[2],faces_coil[3]):
                # "Each coil face must have one neighboring coil face."
                raise UserException(dict_msg[32])
        elif haveCommonLine(faces_coil[0],faces_coil[2]):
            if not haveCommonLine(faces_coil[1],faces_coil[3]):
                # "Each coil face must have one neighboring coil face."
                raise UserException(dict_msg[32])
        elif haveCommonLine(faces_coil[0],faces_coil[3]):
            if not haveCommonLine(faces_coil[1],faces_coil[2]):
                # "Each coil face must have one neighboring coil face."
                raise UserException(dict_msg[32])

    # check the nombre of faces in the regions
    #============================================
    try:
        if is_sym and not is_toothwind:
            checkStandardSymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot)
        elif not is_sym and not is_toothwind:
            checkStandardAsymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot)
        elif is_sym and is_toothwind:
            checkToothwindedSymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot)
        elif not is_sym and is_toothwind:
            checkToothwindedAsymSlot(faces_yoke,faces_coil,faces_tooth,faces_tfoot)
    except:
        raise

########################################################################
# Check if the calculated sector angle and sector number are compatible with the topologie.
#   (sector angle*sn must be equal to 180°  where 'sn' is an even value)
# param: ang: whole sector angle in radians
#        sn: sector numbers
# Raise UserException if error detected
def checkSectorAngle(ang,sn):

    # Check for pole angle: 2*math.pi/ang must be even (at first: integer)
    ang_deg = ang*180/math.pi
    diff = abs(ang_deg-360/round(360/ang_deg))
    debugPrint("\n*** diff angle = "+str(diff)+"\n")
    if diff > eps_ang_deg:
        # exception: "Error: the aperture angle of the part (%s) is incorrect.\nIt must be defined as following: 180/n (with 'n' = integer)"
        raise UserException(dict_msg[2] % str(ang*360/math.pi))

########################################################################
# Check if all the 4 sector points (PS1...PS4) are created in the Flux project
#  if missing sector point => print message
# Param: sector_points: [ ['PSx', x, y, pt-id1, pt-id2...] ... ] where pt-idn points are the superimposed on PSx
#        irad,orad,teta: inner/outer radius, sector angle (in radians)
def checkSectors(sector_points,irad,orad,teta):
    debugPrint("*** checkSectors ***")
    msg = ""
    # 1) Check 5 sector points
    #===========================
    for sp in sector_points:
        if len(sp)<4: # ['PSx', x, y] no superimposed point added
            #exception: "Error: the sector point '%s' is not represented in the project!"
            msg = msg + dict_msg[10] % sp[0] + "\n"

    if msg:
        raise UserException(msg)


    # 2) Check the outer lines of the sector
    #   lines with only 1 face => outer lines, except of lines in the middle of a face (with edgeOrientation=0)
    #========================================
    border_lines = []
    for lin in Line[ALL]:
        faces = Face.selectByRelation(formule='Face.edge',entities=lin)
        if len(faces)==1: # => 'lin' belongs to only one face
            # check if 'lin' is in the middle of the face faces[0]
            f = faces[0]  # 'f': the only face of the line
            edges = f.edge # all the edges of 'f'
            edge_ori = f.edgeOrientation # the edge orientations of all the contour lines
            # if in 'edge_ori' there is a '0' => the line is in the middle of 'f'
            mid_line = False
            for i in range(len(edges)):
                if edges[i]==lin and edge_ori[i]==0:
                    mid_line = True
                    break

            if not mid_line: # => border line
                border_lines.append(lin)


    misplaced_points = [] # points which should be on the sector border
    for bline in border_lines:
        debugPrint("  ** border line : "+str(bline)+" : "+getType(bline))
        p1,p2 = bline.extrema[0], bline.extrema[1] # line start and end points
        x1,y1 = p1.globalCoordinates[0]*1000,p1.globalCoordinates[1]*1000
        x2,y2 = p2.globalCoordinates[0]*1000,p2.globalCoordinates[1]*1000
        r1 = sqrt(x1*x1+y1*y1)
        r2 = sqrt(x2*x2+y2*y2)
        ang1,ang2 = atan2(y1,x1),atan2(y2,x2) # rad

        # a) With the same radius, two points must be the extrema of an arc
        if abs(r1-r2)<eps: # same radius => the line must be an arc
            if not "Arc" in bline.getType():
                # exception: "Error: the sector line Line[%s] must be an arc."
                msg = msg + dict_msg[9] % str(bline) + "\n"
                raise UserException(msg)
            else: # check if arc center == PSC
                x,y,n = getArcCenterAndNormal(bline)
                if abs(x)>eps or abs(y)> eps:
                    raise UserException(dict_msg[13] % str(bline))
        else:
            # b) If segment: the points must be either on the x-axis, or at the teta side
            if bline.getType() == "LineSegment":
                if abs(y1)<eps and abs(y2)<eps:
                    pass # p1 ans p2 are on x-axis => OK
                elif abs(ang1-teta)>eps_ang_rad:
                    if str(p1) not in misplaced_points:
                        misplaced_points.append(str(p1))
                elif abs(ang2-teta)>eps_ang_rad:
                    if str(p2) not in misplaced_points:
                        misplaced_points.append(str(p2))

            else: # c) If arc: at the segment side not accepted
                if abs(ang1-ang2)<eps_ang_rad:
                    debugPrint ("--- arc "+str(bline)+" : "+getType(bline))
                    # "Error: at the sector sides only segments are accepted (the arc Line[%s] is incorrect)."
                    raise UserException(dict_msg[11] % str(bline))

    if misplaced_points:
        for p in misplaced_points:
            # exception: "Error: incorrect sector border line at the Point[%s].",
            msg = msg + dict_msg[8] % p + "\n"
        raise UserException(msg)

########################################################################
# The line at the shaft (if IR) and at the lamination (if OR) must be only one arc
#  if several lines, or not an arc => exception
# Param: inner_or_outer: "INNER" / "OUTER" (INNER: PS1-PS4 shaft line / OUTER: PS2-PS3 lamination line)
#        sector_points: [ ['PSx', x, y, idn] ... ] where idn is the corresponding Flux point id
def checkShaftOrLaminLine(inner_or_outer,sector_points):
    # Get the two Flux point ids at the sector points
    idPSa = idPSb = None
    for p in sector_points:
        if inner_or_outer=="INNER":
            if p[0] == "PS1": idPSa = p[3]
            elif p[0] == "PS4" : idPSb = p[3]
        else: # "OUTER"
            if p[0] == "PS2": idPSa = p[3]
            elif p[0] == "PS3" : idPSb = p[3]
    debugPrint("\n*** checkShaftOrLaminLine ***\nPSa = %s, PSb = %s" % (idPSa,idPSb) )

    # Search for one line connecting PSa and PSb
    linesPSa = Line.selectByRelation(formule='Line.extrema',entities=Point[idPSa]) # lines containing PSa
    linesPSb = Line.selectByRelation(formule='Line.extrema',entities=Point[idPSb]) # lines containing PSb
    common_line = None # line containing both PSa and PSb
    for lin in linesPSa:
        if lin in linesPSb:
            if not common_line:
                common_line = lin # found the common line
            else:
                # more than one line between PS1 and PS4
                raise UserException(dict_msg[12] % (idPSa,idPSb))

    # If no common line => exception
    if not common_line:
        raise UserException(dict_msg[12] % (idPSa,idPSb))

    else: # if the common line is not an arc => exception
        if not "Arc" in getType(common_line):
            raise UserException(dict_msg[12] % (idPSa,idPSb))

########################################################################
# Get the Flux Point instances list between p1 and p2 around 'face'
# Params: xfirst,xlast: axe de symmetry min and max x values
#         axis: axis line (list of LineSegments)
#         p1,p2: axis first and last points
def getCoilFaceBorderPoints(face,xfirst,xlast,axis,p1,p2):
    debugPrint("*** getCoilFaceBorderPoints   face = %s, xfirst = %s, xlast = %s, axis = %s" % (str(face),str(xfirst),str(xlast),str(axis)))

    edges = Line.selectByRelation(formule='inv.Face.edge',entities=face)

    debugPrint("   axis start point = %s, end point = %s" % (str(p1),str(p2)))
    points = [p1] # => init result array
    current_pt = p1
    last_pt = p2
    border_lines = [] # list of border lines (except of axis lines)
    # starting from "p1" => put the coil border points in the "points" list (last point = p2")
    #  and the coil lines in the "border_lines" list (the axis lines are in the "axis" list)
    while len(points)<len(edges)-len(axis)+1:
        for edge in edges:
            if edge.extrema[0]==current_pt and not edge in axis and not edge in border_lines:
                points.append(edge.extrema[1])
                border_lines.append(edge)
                last_pt = current_pt
                current_pt = edge.extrema[1]

            elif edge.extrema[1]==current_pt and not edge in axis and not edge in border_lines:
                points.append(edge.extrema[0])
                border_lines.append(edge)
                last_pt = current_pt
                current_pt = edge.extrema[0]

    debugPrint("\n*** getCoilFaceBorderPoints result: " + str(points))
    return points

########################################################################
# Return a not used Flux id for entities "Point" or "Line",
#  if "diff_from" is specified, it must be different from this id
def getNotUsedId(ent="Point",diff_from=None):
    debugPrint("*** getNotUsedId for "+ent)

    list = ","
    if ent=="Point":
        for p in Point[ALL]:
            list += str(p)+","

    elif ent=="Line":
        for lin in Line[ALL]:
            list += str(lin)+","
    else:
        print "*** ERROR in getNotUsedId ***"

    for i in range(1,len(list)):
        s = ","+str(i)+","
        if not s in list:
            if diff_from:
                if i!=diff_from:
                    print "    id = "+str(i)
                    return i
            else:
                print "    id = "+str(i)
                return i


########################################################################
# Create a perpendicular line from the <corner_point> to the x axis
# Return the id (int) of the line
def cutFaceFromCornerPoint(corner_point):
    x = corner_point.globalCoordinates[0]*1000 # point x coordinate in mm
    pnb = int(str(corner_point)) # point id number (int)

    id_newpt = getNotUsedId("Point")
    id_newline = getNotUsedId("Line")
    openSketcher2dContext()
    createGeometry(coordSystem=CoordSys['XY1'],
        idPoints=[id_newpt],
        coordinatesPoints=[str(x),'0.0','0.0'],
        idLines=[id_newline],
        typeLines=[1],
        pointsOfLines=[pnb,id_newpt])
    healAndSimplifyAllGeometry()
    closeSketcher2dContext()
    buildFaces()
    return id_newline

########################################################################
# Get the list of the two Points between which the division will be done OR
#   if there is an existing point where the coil face must be cut => return the list of the two faces
# Params: face: the face to cut to two equal parts
#         border_points: list of [p1,p2...pn] where p1 and pn are the two ends of the axe of sym
# Return: list of two points OR list of two faces + type of the result ("Point" OR "Face")
def getEdgeToCut(face,border_points):
    debugPrint("*** getEdgeToCut   border_points = "+str(border_points))
    # Fist point and last point of the axe of sym
    pt_first = border_points[0]
    x_first = pt_first.globalCoordinates[0]*1000
    pt_last = border_points[-1]
    x_last = pt_last.globalCoordinates[0]*1000
    x_preced = x_first # last examined point

    nb_border_points = len(border_points)
    # if there are several points at x_first (= perpendicular line at x_first) find the LAST index with x_first
    pindex0 = 0
    for i in range(1,nb_border_points):
        pt = border_points[i]
        x = pt.globalCoordinates[0]*1000
        if abs(x-x_first)<eps:
            pindex0 += 1
        else:
            break

    # (if there are several points at x_last) find the FIRST index with x_first
    pindex1 = 1
    for i in range(1,nb_border_points):
        pt = border_points[i]
        x = pt.globalCoordinates[0]*1000
        if abs(x-x_last)>eps:
            pindex1 += 1
        else:
            break

    debugPrint("*** Edge index0 = %s, index1 = %s" % (str(pindex0),str(pindex1)))

    # If there is only one edge => return the two extrema
    if pindex1-pindex0 == 1: # => edge found
        point1 = border_points[pindex0]
        point2 = border_points[pindex1]
        return [point1,point2], "Point"  # ===>



    # Divide the face by a line starting at a corner point, perpendicular to the axe of sym
    for i in range(pindex0+1,pindex1): # exclude first and last points of the axe
        debugPrint("=== i = "+str(i))
        p = border_points[i] # corner point: start of the new line
        pnb = int(str(p)) # point id number (int)
        x = p.globalCoordinates[0]*1000
        y = p.globalCoordinates[1]*1000
        debugPrint('x='+str(x)+',   x_first='+str(x_first)+', x_last='+str(x_last))
        if x>x_first+eps and x<x_last-eps:
            debugPrint("*** corner point OK : "+str(pnb))
            buildFaces()
            all_faces0 = Face[ALL] # faces before

            # cut face
            id_newline = cutFaceFromCornerPoint(p)

            all_faces = Face[ALL] # faces after
            new_faces = {}  # put in (face id, face area)
            faces_list = []
            for f in all_faces:
                if not f in all_faces0:
                    new_faces[str(f)] = f.computeAreafaces()[0]*1e6
                    debugPrint("*** face="+str(f)+" => area="+str(new_faces[str(f)]))
                    faces_list.append(f)

            # first_face_id = face containing pt_first
            # last_face_id = face containing pt_last
            if pt_first in Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=Face[new_faces.keys()[0]]):
                first_face_id = new_faces.keys()[0]
                last_face_id = new_faces.keys()[1]
            else:
                first_face_id = new_faces.keys()[1]
                last_face_id = new_faces.keys()[0]
            debugPrint("first_face_id = %s, last_face_id = %s" % (str(first_face_id),str(last_face_id)) )

            # If the two faces are equal => the coil face is cut at the point "p"  => return the list of the 2 faces
            if abs(new_faces[first_face_id]-new_faces[last_face_id]) < eps*10:
                debugPrint("One point found : "+str(p))
                return faces_list,"Face"   # ====> return the list of the two Flux faces

            # Test face areas: if the first (with the point 'pt_first') > the second (with 'pt_last'),
            #     then the face must be cut between this point, and the previous point
            # If the first < last => we will take the next border point
            found = False
            debugPrint("new_faces[first_face_id] "+str(new_faces[first_face_id]) )
            debugPrint("new_faces[last_face_id] "+str(new_faces[last_face_id]) )
            if new_faces[first_face_id] > new_faces[last_face_id]:
                point2 = border_points[i]
                point1 = border_points[i-1]
                debugPrint("***  Coil face must be cut between Point[%s] and Point[%s]" % (str(point2),str(point1)))
                found = True
            else:
                debugPrint("*** Get next to "+str(pnb)+" corner point...")
            # reset geom: delete line, simplify
            Line[id_newline].deleteForce()
            healAndSimplifyAllGeometry()
            buildFaces()

            if found:
                debugPrint("*** found => return %s,%s" % (str(point1),str(point2)))
                return [point1,point2], "Point"  # ===>

    return [border_points[pindex1-1],border_points[pindex1]], "Point"  # ===>

########################################################################
# Get the line between two Points
def getEdge(p1,p2):
    p1users = p1.usedBy()
    p2users = p2.usedBy()
    for item in p1users:
        if item in p2users and item in Line[ALL]:
            return item

########################################################################
# Cut the Coil conductor face in the middle (for symmetric slots)
# Params: p1,p2: the two Points on slot side between which the division must be done
#         p1_axis, p2_axis: coil axis def points
def cutFace(p1,p2,p1_axis, p2_axis):
    debugPrint("\n*** cutFace / line to cut between the points = %s,%s " % (str(p1),str(p2)))
    debugPrint("       axis points = "+str(p1_axis)+", "+str(p2_axis)+"\n***********************\n")

    # axis "x" coord in the middle of the edge to cut
    midx = (p1_axis.globalCoordinates[0]+p2_axis.globalCoordinates[0])/2*1000

    # iteration between x1 (of p1) and x2 (of p2) untill the diff face area < eps
    eps_area = eps*10  #  <======
    x1,y1 = p1.globalCoordinates[0]*1000, p1.globalCoordinates[1]*1000  # p1 point x,y coords
    x2,y2 = p2.globalCoordinates[0]*1000, p2.globalCoordinates[1]*1000  # p2 point x,y coords
    h = max(y1,y2) # init height of line
    a1 = 0 # init area1
    a2 = 100 # init area2
    step = (x2-x1)/2 # intervall / 2
    d = step # cut the face at x1+d
    counter = 0
    while abs(a1-a2) > eps_area:
        counter += 1
        debugPrint("\n*** %s. iteration ***\n" % (counter))

        # edge between Point1 and Point2 (edge to reach)
        edge = getEdge(p1,p2)
        debugPrint("*** edge to reach = "+str(edge))

        # if "edge" to reach is a Segment => init "h" by the exact value *1.1 (=> intersection)
        if getType(edge)=="LineSegment":
            h = (y2+y1)/2*1.1

        all_faces0 = Face[ALL] # faces before
        debugPrint("*** all_faces0 = "+str(all_faces0))
        # delete the coil face: select the axis line in the coil face => select the coil face => delete
        ax=Line.selectByCoordinates(coordinates=[midx,0])
        id_axis = int(str(ax)) # num line of the axis
        debugPrint("*** axe = "+str(ax))
        coilface = Face.selectByRelation(formule='Face.edge',entities=Line[id_axis])
        debugPrint("*** delete %s face *** " % (str(coilface)))
        if coilface:
            coilface.deleteForce()

        # get not used Point and Line ids for the line dividing the coil face
        line_id = getNotUsedId("Line")
        pt_id1 = getNotUsedId("Point")
        pt_id2 = getNotUsedId("Point",pt_id1)
        # create cutting line Line[line_id] between the Point[pt_id1] on the axis, and Point[pt_id2] out of the slot

        openSketcher2dContext()
        # create a line with "h" height => may intersect (if there is an arc between p1-p2), or not (if there is a segment)
        createGeometry(coordSystem=CoordSys['XY1'],
                      idPoints=[pt_id1,pt_id2],
                      coordinatesPoints=[str(x1+d),'0.0','0.0',str(x1+d),str(h),'0.0'],
                      idLines=[line_id],
                      typeLines=[1],
                      pointsOfLines=[pt_id1,pt_id2])
        # original number of points (before heal, which may create new intersections)
        nbPoints0 = len(Point[ALL])
        # create intersection between the cutting line and the slot border line
        healAndSimplifyAllGeometry()
        # number of points after heal
        nbPoints1 = len(Point[ALL])

        if nbPoints1==nbPoints0+1: # => 1 intersection
            debugPrint("*** intersection => delete Point["+str(pt_id2)+"]")
            # cut the exceeding point
            Point[pt_id2].deleteForce()
        elif nbPoints1==nbPoints0: # no intersection (line too short => extend line)
            debugPrint("*** extend Line["+str(line_id)+"] to "+str(edge))
            debugPrint("*** 1) LineSegment["+str(line_id)+"].computeLengthLines() = "+str(LineSegment[line_id].computeLengthLines()))
            LineSegment[line_id].extendLineToLine(lineToReach=edge,
                                              pointToExtend=Point[pt_id2])
            debugPrint("*** 2) LineSegment["+str(line_id)+"].computeLengthLines() = "+str(LineSegment[line_id].computeLengthLines()))


        closeSketcher2dContext()
        buildFaces()

        all_faces = Face[ALL] # faces after
        # get the 2 new faces
        new_faces = []
        for f in all_faces:
            if not f in all_faces0:
                new_faces.append(f)
        debugPrint("       new_faces = "+str(new_faces))
        if len(new_faces)<2:
            # "Error in the algorithm dividing the coil conductor into two faces. Please divide it manually into two faces."
            raise UserException(dict_msg[17])



        # f1:=face containing p1; f2:=face containing p2
        if p1 in Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=new_faces[0]):
            f1,f2 = new_faces[0],new_faces[1]
        else:
            f1,f2 = new_faces[1],new_faces[0]
        debugPrint("       f1 = %s, f2 = %s " % (str(f1),str(f2)))

        # areas of the two new faces
        a1 = f1.computeAreafaces()[0]*1e6
        a2 = f2.computeAreafaces()[0]*1e6
        debugPrint("*** Areas:   a1 = %s, a2 = %s" % (str(a1),str(a2)))

        if abs(a1-a2)<=eps_area:
            debugPrint("*** cut in 2 faces OK!")
            return f1,f2            #  ====> OK  :)
        else:
            # continue the iteration: delete mid line + recreate origianl face
            deleteGeometry(lines=[Line[line_id]])
            healAndSimplifyAllGeometry()

            step = step/2
            if a1<a2:
                d = d+step
            else:
                d = d-step

########################################################################
# If there is only one coil face selected => cut into two equal faces in the Sketcher
# Params: face: Flux face instance
#         is_symmetric: boolean
def cutCoilFace(face,is_symmetric):
    debugPrint("\n*** cutCoilFace (Face[%s]) ***" % str(face))
    if not is_symmetric:
        # exception: "Non symmetrical slot must have 4 Coil conductor faces."     ===>  TODO for not sym slots
        raise UserException(dict_msg[16])

    # in the list of edges, find the segment(s) of the axe of symmetry (y=0)
    lines = face.edge
    axis = []
    xfirst = 10000 # the first x coord of the axe (may be more than 1 segments in the axe!)
    xlast = -10000 # the last x coord of the axe
    pfirst = plast = None # first and last axis points (Flux Point instances)
    for lin in lines:
        if lin.getType()=="LineSegment":
            pts = lin.extrema
            p1, p2 = pts[0],pts[1]
            x1 = pts[0].globalCoordinates[0]*1000
            y1 = pts[0].globalCoordinates[1]*1000
            x2 = pts[1].globalCoordinates[0]*1000
            y2 = pts[1].globalCoordinates[1]*1000
            if abs(y1)<eps and abs(y2)<eps:
                axis.append(lin)
                if x2 < x1:
                    # to assure x1 < x2  => invert
                    p2, p1 = pts[0],pts[1]
                    x2 = pts[0].globalCoordinates[0]*1000
                    y2 = pts[0].globalCoordinates[1]*1000
                    x1 = pts[1].globalCoordinates[0]*1000
                    y1 = pts[1].globalCoordinates[1]*1000
                if x1<xfirst:
                    xfirst,pfirst = x1,p1 # stock xfirst and pfirst
                if x2>xlast:
                    xlast,plast = x2,p2   # stock xlast and plast

    if not axis:
        # exception: "In symmetrical slots, each coil face must have a common line with the symmetry axis."
        raise UserException(dict_msg[18])
#     elif len(axis)>1:
#         # exception: "Coil symmetry axis must be made of one single segment."
#         raise UserException(dict_msg[19])
    else:
#         axis = axis[0] # the only segment of the coil axis
        p1_axis, p2_axis = pfirst, plast # coil axis def points

    debugPrint("   coil axe: %s,  points: %s,%s" % (str(axis),str(p1_axis),str(p2_axis)))

    # array of Points on the border of the slot (xfirst,xlast are the axe start->end x coords)
    border_points = getCoilFaceBorderPoints(face,xfirst,xlast,axis,pfirst,plast)

    if batch_mode:
        Session.current.supervisor.putBatchMode() # >>>>>

    # get the two Points between which the division have to be done OR if there is
    #   an existing point where the coil face must be cut => return in res1 the list of the two faces (+ None in res2)
    res,res_type = getEdgeToCut(face,border_points)
    if res_type=="Face":
        f1,f2 = res[0],res[1] # the two faces are in "res1"
    else: # res_type=="Point"
        point1,point2 = res[0],res[1]
        # to divide the 'face', create a segment perpendicular to 'axe' between point1 and point2
        try:
            f1,f2 = cutFace(point1,point2,p1_axis, p2_axis)  # f1,f2: Flux Face instances
        except:
            # "Error in the algorithm dividing the coil conductor into two faces. Please divide it manually into two faces."
            raise UserException(dict_msg[17])

    Session.current.supervisor.resetBatchMode() # <<<<<

    return [f1,f2]

########################################################################
# Get point coordinates table [ [n1,x1,y1,visib1],[n2,x2,y2,visib2] ... ]
#    where n(=point id),x,y(=coords in mm) are strings, visib(=visibility : 1/0)
def getFluxPointCoordinates():
    debugPrint("\n*** getFluxPointCoordinates ***")
    tab_ptnum_x_y_visib = []

    for p in Point[ALL]:
        # get only the points which are used by at least one line
        if "Line" in str(p.usedBy()):
            ptnum = str(p)
            x = str(p.globalCoordinates[0]*1000)
            y = str(p.globalCoordinates[1]*1000)
            if str(p.nature)=='3': # NoExist  / Nature = 1: STANDARD, 2: IN_AIR, 3: NO_EXIST)
                visib = -1
            else:
                visib = 1 if str(p.visibility)=='1' else 0
            debugPrint("  "+ptnum+' : '+x+', '+y+'  -  visib = '+str(visib))
            tab_ptnum_x_y_visib.append([ptnum,x,y,visib])
    return tab_ptnum_x_y_visib

########################################################################
# Get segments points table [ [s1,p1,p2],[s2,p3,p4] ... ]
#    where sn(=segment id),pn(=point id) are strings
def getFluxLineSegmentPoints():
    debugPrint("\n*** getFluxLineSegmentPoints ***")
    tab_linenum_p1_p2 = []
    for seg in LineSegment[ALL]:
        linenum = str(seg)
        pt1 = str(seg.defPoint[0])
        pt2 = str(seg.defPoint[1])
        debugPrint("  "+str(seg)+' : '+str(seg.defPoint))
        tab_linenum_p1_p2.append([linenum,pt1,pt2])
    return tab_linenum_p1_p2

########################################################################
# Get arc points table (+ complete points table with the arc centers)
# param: tab_ptnum_x_y_visib = point table (returned by "getFluxPointCoordinates")
# return: [ [a1,p1,p2,pc1],[a2,p3,p4,pc2] ... ] where an(=arc id),pn(=point id),pcn(=center point id) are strings
#         tab_ptnum_x_y_visib: the input points table with appended arc center points
# Notice: for each type of arcs exist:  extrema [...],
#         coefficients=[      0)     type, (2.0=arc)
#                             1-2-3) xc,yc,zc, (globalCoordinates)
#                             4)     r, (in meters)
#                             5-6-7) a,b,c, (? not ot use)
#                             8)     normal (1.0: trigo, -1.0: clockwise)    ]
# tested for: LineArcRadius, LineArcAngle, LineArcPivotRadiusAnglePoint, LineArc3PTS
def getFluxLineArcPoints(tab_ptnum_x_y_visib):

    debugPrint("\n*** getFluxLineArcPoints ***")
    debugPrint(" ** start : "+str(tab_ptnum_x_y_visib).replace('],',']\n\t\t\t\t'))
    tab_linenum_p1_p2_pc = []

    def treatArc(arc):
        linenum = str(arc)
        pt1 = str(arc.extrema[0])
        pt2 = str(arc.extrema[1])
        xcenter,ycenter,normal = getArcCenterAndNormal(arc)
        debugPrint("  ** "+arc.getType()+" : "+linenum+",  pt1 = "+str(pt1)+", pt2 = "+str(pt2)+", xc = "+str(xcenter)+", yc = "+str(ycenter)+", normal = "+str(normal))

        # create center point in tab_ptnum_x_y (eg. 'PC3_4': point name for center between extrema P3 and P4)
        pc = "C"+pt1+"_"+pt2
        # if the name "pc" exists => modify (add "_")
        modified = 1
        while modified:
            modified = 0
            for item in tab_ptnum_x_y_visib:
                if item[0]==pc:
                    pc += "_"
                    modified = 1
                    break

        # add center point with visibility=-1 => "No exist"
        tab_ptnum_x_y_visib.append([pc,str(xcenter),str(ycenter),-1])
        debugPrint("  ** "+str([pc,str(xcenter),str(ycenter),-1]))

        # si normal== -1  =>  inverse pt1 & pt2
        if normal>0:
            tab_linenum_p1_p2_pc.append([linenum,pt1,pt2,pc])
        else:
            tab_linenum_p1_p2_pc.append([linenum,pt2,pt1,pc])

    #=========================
    for line in Line[ALL]:
        coeff = getCoeff(line)[0]
        if coeff==2.0:
            treatArc(line)

    debugPrint(" ** end : "+str(tab_ptnum_x_y_visib).replace('],',']\n     '))

    return tab_linenum_p1_p2_pc, tab_ptnum_x_y_visib


########################################################################
# Calculate inner/outer diameter + sector number
# Param: tab_coords: [ [n,x,y,visib] ... ]
#        is_symmetric: boolean (1 if symmetric)
# Return: ID,OD,SN,represented sector angle (1/2 sector if sym, 1 sector if not sym)
def getSectorDimensions(tab_coords,is_symmetric):
    debugPrint("\n*** getSectorDimensions ***")
    # minr, maxr: define inner and outer radius
    # teta = max angle
    minr = 100000.0
    maxr = -100000.0
    teta = 0.0 # rad
    for pt in tab_coords:
        x,y,visib = float(pt[1]),float(pt[2]),int(pt[3])
        if abs(x)<eps: x=0
        if abs(y)<eps: y=0
        if visib>0 and (abs(x)>eps or abs(y)>eps): # without the "No exist" points (where visib=-1) and the origo
            debugPrint("  Point : "+str(pt[0])+" - "+ "visible" if visib else "invisible")
            r = sqrt(x*x+y*y)
            minr = min(r,minr)
            maxr = max(r,maxr)
            pt_teta = atan2(y,x)
            pt_teta = (pt_teta+2*math.pi)%(2*math.pi)
            debugPrint("\t\tx = %6.3f, y = %6.3f, teta = %6.3f" % (x,y,pt_teta*180/math.pi))
            teta = max(teta, pt_teta)

    # angle of a whole sector
    sector_ang = 2*teta if is_symmetric else teta
    sn =  int(round(2*math.pi/sector_ang))
    debugPrint("\n  ir = "+str(minr)+", or = "+str(maxr)+", sn = "+str(sn))
    return 2*minr,2*maxr,sn,teta


########################################################################
# Return the sector points with the superimposed point ids,
# each item of the returned array contains: ['PSx', x, y, pt-id1, pt-id2...]
# eg. returned table: [['PSC', 0.0, 0.0, '1', '183', '56'],       # <== 3 point id added: '1', '183', '56'
#                      ['PS1', 30.0, 0, '227'],                   # <== 1 point id added: '227'
#                      ['PS2', 87.3999504405, 0, '208'],          # <== 1 point id added: '208'
#                      ['PS3', 80.74702535447878, 33.44651302310928],             # <== 0 point id added (not found!)
#                      ['PS4', 27.716385975338603, 11.480502970952694, '165']]    # <== 1 point id added: '165'
def getPointsOnSectorPoints(tab_n_x_y_visib,id,od,teta,inner_or_outer):
    # 5 sector points to delete from the points table
    if inner_or_outer.upper() == "INNER":
        sector_points = [['PSC',0.0,0.0],
                         ['PS1',id/2,0],
                         ['PS2',od/2,0],
                         ['PS3',od/2*cos(teta), od/2*sin(teta)],
                         ['PS4',id/2*cos(teta), id/2*sin(teta)]  ]
    else: # "OUTER"
        sector_points = [['PSC',0.0,0.0],
                         ['PS1',id/2*cos(teta), id/2*sin(teta)],
                         ['PS2',od/2*cos(teta), od/2*sin(teta)],
                         ['PS3',od/2,0],
                         ['PS4',id/2,0]  ]

    # append to the 5 "sector_points" items the corresponding superimposed point numbers
    for pt in tab_n_x_y_visib:
        x,y = float(pt[1]),float(pt[2])
        for sp in sector_points:
            sx,sy = sp[1],sp[2]
            if abs(x-sx)<eps and abs(y-sy)<eps:
                id = pt[0]
                sp.append(id)
                break

    debugPrint("\n  sector points : ".join(str(w) for w in sector_points))

    return sector_points

########################################################################
# Return the corresponding sector point id (in case of superimposed point), or the original ptid
# Param: sector_points: [ ['PSx', x, y, pt-id1, pt-id2...], ... ] with 5 items for PSC,PS1...PS4
#        ptid: point id (eg:'208')
def getCorrespondingSectorPointId(sector_points,ptid):
    for sp in sector_points: # sp: ['PSx', x, y, pt-id1, pt-id2...]
        spid,spids = sp[0],sp[3:]
        for i in spids:
            if i == ptid:
                return spid[1:]
    return ptid

########################################################################
# Replace the points superimposed to sector points, by the corresponding sector point ids.
# Param: line_points [ [id,pt1,pt2], ... ] to make changes in
#        sector_points: [ ['PSx', x, y, pt-id1, pt-id2...], ... ]
# In <line_points> change ptn by PSx, if ptn is present in an item of <sector_points>.
# Return the modified <line_points>
def replacePoints(line_points,sector_points):
    new_line_points = []
    for line in line_points: # line=[id,pt1,pt2...]
        lineid,lpoints = line[0],line[1:] # lineid=id, lpoints=[pt1,pt2...]
        new_line = [lineid] # init with old [id]
        for p in lpoints: # pt1
            new_id = getCorrespondingSectorPointId(sector_points,p)
            new_line.append(new_id)
        new_line_points.append(new_line)
    return new_line_points

########################################################################
# Delete the points replaced by "replacePoints"
# Param: sector_points: [ ['PSx', x, y, pt-id1, pt-id2...], ... ]
#        flux_point_coordinates: [ [n1,x1,y1,visib1]... ]
def deleteReplacedPoints(flux_point_coordinates,sector_points):
    # get the not used point ids: all the ids in "sector_points" (replaced by a sector point)
    pts_to_delete = []
    for p in sector_points:
        ids = p[3:]
        for i in ids:
            if not i in pts_to_delete:
                pts_to_delete.append(i)
    debugPrint("\n*** pts_to_delete : "+str(pts_to_delete))

    # new list [ [n1,x1,y1,visib1]... ] in "new_flux_point_coordinates"
    new_flux_point_coordinates = []
    for pt in flux_point_coordinates:
        id = pt[0]
        if not id in pts_to_delete:
            new_flux_point_coordinates.append(pt)

    debugPrint("\n*** Points at the end of deleteReplacedPoints : \n   "+str(new_flux_point_coordinates).replace('[','').replace('],','\n   '))

    return new_flux_point_coordinates

########################################################################
# Get the radius IR or OR where the points are invisible
#  (inner sector inner radius, outer sector outer radius is invisible)
def getInvisibleRadius(inner_or_outer,id,od):
    res = od/2 if "OUT" in inner_or_outer.upper() else id/2
    return res

########################################################################
# Test if a point is on a sector border
# Param: pid: point id (eg:'25')
#        point_coordinates: [ [pid1,x1,y1,visib1] ... ]
#        teta: sector angle (rad)
#        r1,r2: sector border radius (r2 may be None => will not be tested)
# Return: 1=border point / 0=no
def isSectorBorderPoint(pid,point_coordinates,teta,r1,r2=None):
    # sector point = border point => return 1
    if pid in ['SC','S1','S2','S3','S4']:
        return "sector-point"

    # search for the point 'pid' in 'point_coordinates'
    for pt in point_coordinates:
        if pt[0] == pid: # found
            break

    x,y = float(pt[1]),float(pt[2])
    r = sqrt(x*x+y*y)
    angle_deg = atan2(y,x)*180.0/math.pi
    teta_deg = teta*180.0/math.pi
    # Test: at first on the 2 segment-sides, than on the 2 arcs
    if abs(y)<eps: # on the x axis
        res = "x-axis"
    elif abs(angle_deg-teta_deg)<eps_ang_deg: # on the teta side   (sector angle tolerance is defined by 'eps_ang_deg')
        res = "teta-side"
    elif abs(r1-r)<eps: # on the inner/outer radius
        res = "arc-point"
    elif r2 and abs(r2-r)<eps: # on the other inner/outer radius (if not None)
        res = "arc-point"
    elif abs(x)<eps and abs(teta-math.pi/2)<eps: # 2 poles teta border
        res = "teta-side-for-2-poles"
    else:
        res = 0
    return res

########################################################################
# Get the visibility of the 5 sector points
# Param: id: 'SC'/'S1'/'S2'/'S3'/'S4'
#        inner_or_outer: "INNER"/"OUTER" sector
#        verbose: if true return => "Visible"/"Invisible", if false => 1/0
# Return: if verbose then "Visible"/"Invisible", else 1/0
def getSectorPointVisibility(id,inner_or_outer,verbose=0):
    # return "Visible"/"Invisible"
    if verbose:
        if id in ['S1','S4']: # visible if outer sector
            res = "Visible" if inner_or_outer=="OUTER" else "Invisible"
        elif id in ['S2','S3']: # visible if inner sector
            res = "Visible" if inner_or_outer=="INNER" else "Invisible"
        elif id in ['SC']: # center allways invisible
            res = "Invisible"
    # return True/False
    else:
        if id in ['S1','S4']: # visible if outer sector
            res = 1 if inner_or_outer=="OUTER" else 0
        elif id in ['S2','S3']: # visible if inner sector
            res = 1 if inner_or_outer=="INNER" else 0
        elif id in ['SC']: # center allways invisible
            res = 0
    debugPrint("*** getSectorPointVisibility : "+id+" : "+str(res))
    return res

########################################################################
# Append the visibility at the end of each item in "line_points" (visibility of the lines)
#   Invisible: border segments + inner sector inner arc(s) / outer sector outer arc(s)
#     exception: magnet region at sector border => magnet line must be visible
# Param: point_coordinates: [ [p1,x1,y1] ... ]
#        line_points: [ [s1,p1,p2] ... ] for the segments, [ [a1,p1,p2,pc1] ... ] for the arcs (all the points)
#        r_invisible: id/2 for inner sector or od/2 for outer sector
#        teta: sector angle
#        visible_lines: magnet edges to set visible
#        inner_or_outer: "INNER"/"OUTER" or None=not an arc (=> border segment => allways invisible)
# Return: line_points (I/O)
def setLineVisibilities(point_coordinates,line_points,r_invisible,teta,visible_lines,inner_or_outer=None):

    def isInvisibleBorderLine(pt1,pt2,inner_or_outer):
        if not inner_or_outer: # None => border segment => "Invisible"
            return 1
        elif inner_or_outer=="INNER": # inner arc (between 'S1' and 'S4') invisible
            return (pt1 in ['S1','S4'] and pt2 in ['S1','S4'])
        elif inner_or_outer=="OUTER": # outer arc (between 'S2' and 'S3') invisible
            return (pt1 in ['S2','S3'] and pt2 in ['S2','S3'])
        else:
            debugPrint("\n\t***** ERROR in isInvisibleBorderLine *****\n")

    debugPrint("\n*** setLineVisibilities ***")
    for line in line_points:
        line_id = line[0]
        if line_id in visible_lines:
            # visible magnet line
            line.append(1)
        else:
            pt1,pt2 = line[1],line[2] # id of the 2 end points (eg:'25' or 'S1')

            b1 = isSectorBorderPoint(pt1,point_coordinates,teta,r_invisible)
            b2 = isSectorBorderPoint(pt2,point_coordinates,teta,r_invisible)
            # => b1, b2 may be "x-axis", "teta-side","arc-point"
            debugPrint("====== "+str(line_id)+"  -  "+pt1+" : "+str(b1)+", "+pt2+" : "+str(b2))

            # if the 2 points are border points => the line is invisible
            if b1 and b2 and isInvisibleBorderLine(pt1,pt2,inner_or_outer):
                line.append(0)
            else:
                line.append(1)

    debugPrint(str(line_points).replace('[',' ').replace('],','\n').replace(']',''))
    return line_points

########################################################################
# Adjust point visibilities (on border segments):
#          point connected to invisible lines => set point invisible (except of PSn)
# Params: flux_point_coordinates: [[n1,x1,y1,visib1],...]
#         flux_line_segment_points: [[s1,p1,p2,visib1],...]
########################################################################
def adjustPointVisibilities(flux_point_coordinates,flux_line_segment_points,flux_line_arc_points):
    debugPrint("\n*** adjustPointVisibilities")
    for pt in flux_point_coordinates:
        n,v = str(pt[0]),pt[3]
        if v: # visible point: must to be set invisible (if connected only to invisible lines)
            debugPrint("\n   visible point : "+n)
            conn_to_visib_line = False
            nb_connections = 0
            for lin in flux_line_segment_points+flux_line_arc_points:
                line_visibility = lin[-1] # last element (3. if segment, 4. if arc)
                p1,p2 = str(lin[1]),str(lin[2])
                debugPrint("      visible line points: %s, %s" % (p1,p2))
                if n==p1 or n==p2: # the line contains <pt>
                    nb_connections += 1
                    if line_visibility: # visible line found
                        conn_to_visib_line = True
                    debugPrint("   the point is connected to the visible line : "+str(lin[0]))

            if not conn_to_visib_line:
                if nb_connections: # connected to invisible lines => set invisible
                    pt[3] = 0
                else:
                    pt[3] = -1 # not connected => set to NoExist


    return flux_point_coordinates


########################################################################
# Return minx,maxx,miny,maxy (globalCoordinates in meter) of all the Points of the Flux project
def getGeomMinMaxCoordinates():
    global eps
    minx = miny = 100000
    maxx = maxy = -100000
    for p in Point[ALL]:
        if str(p.nature)=='1': # Standard
            gc = p.globalCoordinates
            x,y = gc[0],gc[1]
            if abs(x)>eps or abs(y)>eps: # filter [0,0]
                minx = min(minx,x)
                maxx = max(maxx,x)
                miny = min(miny,y)
                maxy = max(maxy,y)
    minx = minx*1000
    maxx = maxx*1000
    miny = miny*1000
    maxy = maxy*1000
    if abs(minx)<eps: minx=0
    if abs(miny)<eps: miny=0
    return minx,maxx,miny,maxy

########################################################################
# Check if all the faces could be detected for region assignment
# Param: dict_face_points (key = face id; value = [x,y])
########################################################################
def checkIdentifiedFaces(dict_face_points):
    if len(dict_face_points.keys()) != len(Face[ALL]):
        keys = dict_face_points.keys()
        for f in Face[ALL]:
            if not str(f) in keys:
                print (dict_msg[70] % (str(f)))

########################################################################
# Get a dict with face number (str) and x,y coordinates for each face : { n1 : [x1,y1]  ... }
# Param: id,od,teta: inner & outer diameters, sector angle
# Return:  { f1 : [x1,y1]  ... }
def getFacePoints(id,od,teta):
    debugPrint("\n*** getFacePoints ***")
    dict_face_points = {} # key = face id; value = [x,y]
    all_faces = Face[ALL]
    nb_faces = len(all_faces)
    minx,maxx,miny,maxy = getGeomMinMaxCoordinates()  # in "mm"
    debugPrint(" ** minx,maxx,miny,maxy : "+str(minx)+", "+str(maxx)+", "+str(miny)+", "+str(maxy))
    debugPrint(" ** teta = "+str(teta*180.0/math.pi))
    debugPrint(" ** nb_faces = "+str(nb_faces))

    # Test if a point is the section
    def isInTheSection(x,y):
        r = sqrt(x*x+y*y)
        ang = math.atan2(y,x)
        ok_r = id/2+eps<r<od/2-eps
        ok_ang = eps_ang_rad < ang < teta-eps_ang_rad
        return ok_r and ok_ang

    # Test if the (x,y) point is on an existing LineSegment (with eps tolerance), tests the extrema too
    def isPointOnSegment(x,y):
        for lin in LineSegment[ALL]:
            p1,p2 = lin.defPoint[0], lin.defPoint[1]
            p1x, p1y = p1.globalCoordinates[0]*1000, p1.globalCoordinates[1]*1000
            p2x, p2y = p2.globalCoordinates[0]*1000, p2.globalCoordinates[1]*1000
            # (x,y) is on p1
            if abs(x-p1x)<eps and abs(y-p1y)<eps:
                debugPrint("   *** isPointOnSegment (1) : x = %s, y = %s  => line %s" % (str(x),str(y),str(lin)))
                return True
            # (x,y) is on p2
            if abs(x-p2x)<eps and abs(y-p2y)<eps:
                debugPrint("   *** isPointOnSegment (2) : x = %s, y = %s  => line %s" % (str(x),str(y),str(lin)))
                return True
            # On the segment?
            if abs(p1x-p2x)<eps:
                if abs(p1x-x)<eps and min(p1y,p2y)<y<max(p1y,p2y):
                    debugPrint("   *** isPointOnSegment (3) : x = %s, y = %s  => line %s" % (str(x),str(y),str(lin)))
                    return True
            else:
                m = (p1y-p2y)/(p1x-p2x)
                if min(p1x,p2x)<x<max(p1x,p2x):
                    d = abs(x-m*y+p1x-p1y)/sqrt(1+m*m)
                    if d<eps:
                        debugPrint("   *** isPointOnSegment (4) : x = %s, y = %s  => line %s" % (str(x),str(y),str(lin)))
                        return True
        return False

    # Test if a point is on the face border line. (arc center points must be refused)
    def isFaceBorderPoint(p):
        if p.nature.name.startswith('NO_EXIST'):
            return False
        users = p.usedBy()
        for user in users:
            if user.getType() in ['LineArcPivotPoint','LineArcPivotRadiusAnglePoint'] :
                if user.defPoint[2]!=p:
                    return True
            elif 'Line' in user.getType():
                return True
        debugPrint("=== the %s is not a border point : " % (str(p)))
        return False


    # For each faces: calculate the centroid point coordinates (x,y), select a face by its coordinates (f1),
    #  and if the point is inside of the sector, put in "dict_face_points" =>  dict_face_points[f1] = [x, y]
    def initByFaceCentroids():
        debugPrint("\n*** initByFaceCentroids ***")
        for f in Face[ALL]:
            points = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',
                                            entities=Face[str(f)]) # =>  [PointCoordinates[49], PointCoordinates[51]]
            n = len(points) # number of points
            if n<3:
                break
            xsum = ysum = ptnumber = 0 # init centroid
            for p in points:
                # circle center points must not be used (center: nature='NO_EXIST')
                if isFaceBorderPoint(p):
                    xsum += p.globalCoordinates[0] # in 'm'
                    ysum += p.globalCoordinates[1]
                    ptnumber += 1 # point counter
            # centroid coordinates (=> mm)
            x,y = xsum/ptnumber*1000, ysum/ptnumber*1000
            # select face by calculated centroid
            f1 = Face.selectByCoordinates(coordinates=[x, y])
            debugPrint("  orig.face: "+str(f)+", result face: "+str(f1)+",   x = "+str(x)+", y = "+str(y))
            # add found face to 'dict_face_points' (if not exists)
            if isInTheSection(x,y) and not isPointOnSegment(x,y) and f==f1:
                if not str(f1) in dict_face_points.keys():
                    dict_face_points[str(f1)] = [x, y]

        debugPrint("*** initByFaceCentroids end : \ndict_face_points = "+str(dict_face_points))

    # Brows the sector on a grid, point by point,
    # if the grid point is in the sector, select a face by its coordinates,
    # if this face is not yet in "dict_face_points" => add face and point coordinates
    # Repeat it untill reaching the total number of the faces.
    # If not enough points found => repeat with a finer grid
    def selectByGridPoints():
        grid_nb = 0        # <=== grid nb init value ...
        grid_step = 10     #       ...  to add to grid_step (en boucle if not all found)

        print "\nDetection of faces  (if there are small faces, it may take a few minutes) ..."
        found = len(dict_face_points.keys())
        while (found < nb_faces) and (grid_nb <= 100) :
            debugPrint("\n*** found = "+str(found)+", grid_nb = "+str(grid_nb))
            grid_nb += grid_step    # 10, 20, 30 ... in the loop
            grid_lenx = (maxx-minx)/grid_nb # distx/10, distx/20,  ... in the loop
            grid_leny = (maxy-miny)/grid_nb # disty/10, disty/20,  ... in the loop
            debugPrint("grid_nb = "+str(grid_nb)+", grid_lenx = "+str(grid_lenx)+", grid_leny = "+str(grid_leny))

            for i in range(1,grid_nb):
                x = minx + i*grid_lenx
                for j in range(1,grid_nb):
                    y = miny + j*grid_leny
                    if isInTheSection(x,y):
                        #debugPrint("i="+str(i)+", j="+str(j)+"  x= "+str(x)+"  y= "+str(y))
                        f = Face.selectByCoordinates(coordinates=[x, y])
                        #debugPrint("found="+str(found)+",  i="+str(i)+", j="+str(j)+"  face = "+str(f))
                        if str(f) not in dict_face_points.keys():
                            found +=1
                            debugPrint("found="+str(found)+",  face ="+str(f)+",    x= "+str(x)+"  y= "+str(y))
                            print "  found %s of %s ..." % (str(found),str(nb_faces))
                            dict_face_points[str(f)] = [x, y]
                            if found==nb_faces:
                                break

    #===================
    initByFaceCentroids()
    selectByGridPoints()

    debugPrint("\n*** dict_face_points (2) : "+str(dict_face_points).replace('{','\n{    ').replace('],','],\n   '))
    return dict_face_points


########################################################################
# Add region types to "face_location" dict items
# Param : face_location: (input AND output param)
#             input  { f1 : [x1,y1]  ... } =>  output { f1 : [x1,y1,reg1]  ... }
#         region_dict: { <region name in FM> : [faces list], ...}
#             eg:{"Magnet" : [FaceAutomatic[n1],FaceAutomatic[n2]...], "Yoke" : [FaceAutomatic[n3],...], ... }
def fillRegionTypes(face_location,region_dict,pardef="Hole"):
    debugPrint("\n*** fillRegionTypes ")
    debugPrint("\nface_location = "+str(face_location))
    debugPrint("\nregion_dict = "+str(region_dict).replace(']],',']],\n\t\t')+"\n")

    for fid in face_location.keys():
        debugPrint("fid = "+str(fid))
        for regname in region_dict.keys():
            face_list = region_dict[regname]
            for face in face_list:
                f = str(face)
                if fid == f:
                    face_location[fid].append(regname)

    # If there are face without selected region => fill as <pardef>
    for fid in face_location.keys():
        coords = face_location[fid]
        if len(coords)==2: # no region
            coords.append(pardef)

    return face_location


########################################################################
# Get the list of the visible magnet face edges.
#   The magnet edges are allways visible, except at the axis of the symmetry (if sym component)
#   At the 'teta border' the magnet edges are visible (lines separating 2 poles N/S), but the other
#   border lines are invisible, that is why we must distinguish magnet lines.
# Param : region_dict: {"Magnet" : [face1, face2 ...], ... }  face ids of the Magnet region
#         is_symmetric: boolean, 1=symmetric.
def getVisibleMagnetLineIds(region_dict,is_symmetric):
    res = []
    for mag_face in region_dict["Magnet"]:
        mag_lines = mag_face.edge
        for mag_line in mag_lines:
            mag_line_points = mag_line.extrema
            y1 = mag_line_points[0].globalCoordinates[1]
            y2 = mag_line_points[1].globalCoordinates[1]
            if abs(y1)<eps and abs(y2)<eps and is_symmetric:
                pass
            else:
                res.append(str(mag_line))

    debugPrint("\n*** getVisibleMagnetLineIds : "+str(res))

    return res

########################################################################
# Get the list of the slot face edges. (The slot edges are allways visible)
def getVisibleSlotLineIds(region_dict):
    res = []
    for slot_face in region_dict["Coil conductor"]:
        slot_lines = slot_face.edge
        for slot_line in slot_lines:
            res.append(str(slot_line))

    debugPrint("\n*** getVisibleSlotLineIds : "+str(res))

    return res

########################################################################
# To allow more flexibility at the sector borders (put more or less part then the calculated "SN" in the motor, or modify ID,OD,
# detect the border points, and replace the numerical values by parametrized formulas.
# Params: flux_point_coordinates array [ [n1,x1,y1,visib1]... ] (with string items)  -  I/O parameter
#         id,od,sn,teta: inner/outer diameters, sector number, sector angle (in radians)
# eg: we want to have in the xls file     X10	117.309442213     => replaced by   123.35*ul*Cosd(VE)
#                                         Y10	38.116148329      => replaced by   123.35*ul*Sind(VE)
#     in 'point_coordinates' the item ['10','117.309442213','38.116148329','1'] will be replaced by
#                                     ['10','123.35*ul*Cosd(VE)','123.35*ul*Sind(VE)','1']
def parametrizeSectorBorderPoints(point_coordinates,id,od,sn,teta):

#----------------------------------------------------------------------
# If a point of an arc is closed to the border (in the 'eps' interval) the parametrized geometry
# wants to deforme the arc => the deformed center with the two ending points does not forme an arc.
# TODO : to test if there is an arc (except of the inner and outer borders) connected to the
#     borders, if there is one => do not parametrize the borders; else it can be parametrized
#----------------------------------------------------------------------
#
#     irad, orad = float(id)/2, float(od)/2
#
#     for i in range(len(point_coordinates)):
#         p = point_coordinates[i]
#         id,x,y,visib = p[0], float(p[1]), float(p[2]) ,p[3]
#         ang = atan2(y,x)
#         ang_deg = ang*180/math.pi
#         r = sqrt(x**2+y**2)
#
#         # if p on the 'teta' border => replace x,y in the array
#         if abs(ang-teta)<eps_ang_deg/180*math.pi:
#             newx = str(r)+'*ul*Cosd(VE)'
#             newy = str(r)+'*ul*Sind(VE)'
#             point_coordinates[i] = [id,newx,newy,visib]
#
#         # if p on the 'id/2' arc => replace x,y in the array
#         if abs(r-irad)<eps:
#             r = sqrt(x**2+y**2)
#             newx = 'IR*Cosd('+str(ang_deg)+'*uv)'
#             newy = 'IR*Sind('+str(ang_deg)+'*uv)'
#             point_coordinates[i] = [id,newx,newy,visib]
#
#         # if p on the 'od/2' arc => replace x,y in the array
#         if abs(r-orad)<eps:
#             r = sqrt(x**2+y**2)
#             newx = 'OR*Cosd('+str(ang_deg)+'*uv)'
#             newy = 'OR*Sind('+str(ang_deg)+'*uv)'
#             point_coordinates[i] = [id,newx,newy,visib]

    return point_coordinates


########################################################################
# Return an array with the bording points of a Flux Face instance
# Replace the "Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=Face[...])"
#   which function returns the arc centers too! => BUG in Flux
########################################################################
def getFaceBorderPoints(face):
    points = []
    border_lines = Line.selectByRelation(formule='inv.Face.edge',entities=face)
    for lin in border_lines:
        extr = lin.extrema
        if not extr[0] in points: points.append(extr[0])
        if not extr[1] in points: points.append(extr[1])
    return points


########################################################################
# In a list of 2 faces put at index "0" the face closed to airgap, at "1" the other face.
#   INNER slot: index "0" has the max radius, index "1" the min radius
#   OUTER slot: index "0" has the min radius, index "1" the max radius
#   (Search for the points with minx, maxx)
# Param: faces: list of two (coil) faces (Flux instances)
#        inner_or_outer: "INNER" or "OUTER"
# Return a sorted list with the two faces
def sortCoilsInCoilGroup(faces,inner_or_outer):
    debugPrint("\n*** sortCoilsInCoilGroup; faces = "+str(faces))
    f1,f2 = faces[0],faces[1]
#     points1 = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=Face[int(str(f1))])
#     points2 = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',entities=Face[int(str(f2))])
    points1 = getFaceBorderPoints(f1)
    points2 = getFaceBorderPoints(f2)
    minr1 = minr2 = 1000000
    for p in points1:
        x,y = p.globalCoordinates[0],p.globalCoordinates[1]
        r = sqrt(x*x+y*y)
        minr1 = min(minr1,r)
    for p in points2:
        x,y = p.globalCoordinates[0],p.globalCoordinates[1]
        r = sqrt(x*x+y*y)
        minr2 = min(minr2,r)
    debugPrint("... Face %s min dist = %f" % (str(f1),minr1))
    debugPrint("... Face %s min dist = %f" % (str(f2),minr2))

    debugPrint(inner_or_outer)
    if inner_or_outer == "OUTER":
        if minr1<minr2:
            return [f1,f2] # keep original order
        else:
            return [f2,f1] # invert order
    else: # "INNER"
        if minr1>minr2:
            return [f1,f2] # keep original order
        else:
            return [f2,f1] # invert order


########################################################################
# Detecte and add the intercoil faces to the "face_location" dict
# (symmetrical and asymmetrical slots: allways 2 intercoil faces)
# Param: face_location: { f1 : [x1,y1,reg]  ... }
#        is_symmetric: Boolean
#        inner_or_outer: "INNER" or "OUTER"
#        faces_coil: list of Flux face instances
def addIntercoilFaces(face_location,is_symmetric,inner_or_outer,faces_yoke,faces_coil,faces_tooth,faces_tfoot):
    debugPrint("\n*** addIntercoilFaces; face_location = "+str(face_location))
    debugPrint("***                    faces_coil = "+str(faces_coil))

    intercoil_faces = [] # init

    if is_symmetric:
        axis_lines = getAxisLines()
        axis_line_faces = getFacesOfLines(axis_lines)
        debugPrint("*** axis_line_faces : "+str(axis_line_faces))

        # In the coil list: put in [0] the coil at the opening, in [1] the coil at the bottom
        faces_coil = sortCoilsInCoilGroup(faces_coil,inner_or_outer)
        debugPrint("*** coil faces: bottom: %s, opening: %s " % (str(faces_coil[1]),str(faces_coil[0])))

        # 1) find first intercoil face:
        for f in axis_line_faces:
            if not f in faces_yoke+faces_coil+faces_tooth+faces_tfoot:
                debugPrint("... test face "+str(f))
                if haveCommonLine(f,faces_coil[1]):
                    # f: intercoil face at the bottom
                    debugPrint("... test face "+str(f)+"  =>  has commun line with the bottom coil")
                    intercoil_faces = [f]
                    # if the intercoil face has 2 coil neighbours => keep this face
                    if haveCommonLine(f,faces_coil[0]):
                        break
        if len(intercoil_faces)==0:
            # "Symmetrical toothed-winded slot: Unable to detect 2 intercoil faces."
            raise UserException(dict_msg[27])

        debugPrint("*** intercoil_faces 1 : "+str(intercoil_faces))

        # 2) find second intercoil face:
        for f in axis_line_faces: # on the axis
            if len(intercoil_faces)<2: # not found yet (only 1 face found)
                debugPrint("... face ... : "+str(f))
                if not f in faces_yoke+faces_coil+faces_tooth+faces_tfoot+intercoil_faces: # not in the assigned faces lists
                    debugPrint("... face ...... : "+str(f))
                    if haveCommonLine(f,intercoil_faces[0]): # next to the first intercoil face
                        if haveCommonLine(f,faces_coil[0]) or haveCommonLine(f,faces_coil[1]): # next to a coil face
                            intercoil_faces.append(f)

        debugPrint("*** intercoil_faces 2 : "+str(intercoil_faces))

        if len(intercoil_faces)<2:
            # "Symmetrical toothed-winded slot: Unable to detect 2 intercoil faces."
            raise UserException(dict_msg[27])


    else: # Asymmertical
        # Put the coil faces into two groups (1 group = 2 neighboring faces)
        if haveCommonLine(faces_coil[0],faces_coil[1]):
            coil_group1 = [faces_coil[0],faces_coil[1]]
            coil_group2 = [faces_coil[2],faces_coil[3]]
        elif haveCommonLine(faces_coil[0],faces_coil[2]):
            coil_group1 = [faces_coil[0],faces_coil[2]]
            coil_group2 = [faces_coil[1],faces_coil[3]]
        elif haveCommonLine(faces_coil[0],faces_coil[3]):
            coil_group1 = [faces_coil[0],faces_coil[3]]
            coil_group2 = [faces_coil[1],faces_coil[2]]

        # assure that coil_group1 is at the lower position (under the "axis" in the middle of the slot)
        x1,y1 = getCenter(coil_group1)
        x2,y2 = getCenter(coil_group2)
        if atan2(y1,x1)>atan2(y2,x2):
            tmp = coil_group1
            coil_group1 = coil_group2
            coil_group2 = tmp

        # In the two groups: put in [0] the coil at the opening, in [1] the coil at the bottom
        coil_group1 = sortCoilsInCoilGroup(coil_group1,inner_or_outer)
        coil_group2 = sortCoilsInCoilGroup(coil_group2,inner_or_outer)
        debugPrint("*** sorted coil_group1 = "+str(coil_group1)+"\n*** sorted coil_group2 = "+str(coil_group2))
        #--------------------------

        debugPrint("*** searching for intercoil faces...")
        # 1) Find faces neighbouring with the bottom coil faces
        poss_bot_intercoil_faces = []
        not_accepted_faces = faces_yoke+faces_coil+faces_tooth+faces_tfoot
        for f in Face[ALL]:
            if not f in not_accepted_faces :
                debugPrint("... testing face (for bottom) "+str(f))
                if haveCommonLine(f,coil_group1[1]) and haveCommonLine(f,coil_group2[1]):
                    debugPrint("... between the two bottom coils, so keep face "+str(f))
                    # f: intercoil face at the bottom
                    poss_bot_intercoil_faces.append(f)

        # 2) Find faces neighbouring with the top coil faces
        poss_top_intercoil_faces = []
        not_accepted_faces = faces_yoke+faces_coil+faces_tooth+faces_tfoot+poss_bot_intercoil_faces
        for f in Face[ALL]:
            if not f in not_accepted_faces :
                debugPrint("... testing face (for top) "+str(f))
                if haveCommonLine(f,coil_group1[0]) and haveCommonLine(f,coil_group2[0]):
                    debugPrint("... between the two top coils, so keep face "+str(f))
                    # f: intercoil face at the bottom
                    poss_top_intercoil_faces.append(f)

        # Check if there is at least one face in each list
        if not poss_bot_intercoil_faces or not poss_top_intercoil_faces:
            # "Assymetrical toothed-winded slot: Unable to detect 2 intercoil faces."
            raise UserException(dict_msg[28])

        # 3) Find the two neighbouring faces in the <poss_bot_intercoil_faces> and <poss_top_intercoil_faces>
        intercoil_faces = []
        for f1 in poss_bot_intercoil_faces:
            for f2 in poss_top_intercoil_faces:
                if haveCommonLine(f1,f2):
                    intercoil_faces = [f1,f2]

        debugPrint("*** intercoil_faces result : "+str(intercoil_faces))

        # In certain cases the algo may not detect the needed faces ...
        # "If the region assignments do not meet your needs, please modify the values ??of the 'Face location / Nature' combo in the resulting Excel file!"
        print dict_msg[60]

    # Modify the region in the "face_location" dict
    if len(intercoil_faces)<2:
        # "For toothed winding design, exactly two intercoil regions are required."
        raise UserException(dict_msg[27])
    else:
        # set the region in the "face_location" dict
        face_location[str(intercoil_faces[0])][2] = "Insulator intercoil"
        face_location[str(intercoil_faces[1])][2] = "Insulator intercoil"

    return face_location


########################################################################
#                     Writing functions                                #
########################################################################

########################################################################
# Write "Family" block header lines
# part_type = "MAGNET"  # or "SLOT"
# inner_or_outer = "INNER" # or "OUTER"
# is_conseq: Boolean
# is_toothWinding: Boolean
def writeHeaderFamily(outfile,part_type,inner_or_outer,is_symmetric,is_conseq=0,is_toothWinding=0):
    outfile.write('\nFamily\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Version\t1.0.0\n',is_bold=1,cell_colors=["ORANGE"])

    pt = "Inner " if "INNER" in inner_or_outer.upper() else "Outer "
    t = "Magnet" if "MAG" in part_type.upper() else "Slot"
    outfile.write('Type\t'+pt+t+'\n',is_bold=1,cell_colors=["ORANGE"])

    sym = "Yes" if is_symmetric else "No"
    outfile.write('Symmetry\t'+sym+'\n',is_bold=1,cell_colors=["ORANGE"])


    if "MAG" in part_type.upper():
        if is_conseq:
            outfile.write('Consequent pole\tYes\n',is_bold=1,cell_colors=["ORANGE"])
        else:
            outfile.write('Consequent pole\tNo\n',is_bold=1,cell_colors=["ORANGE"])
    else: # Slot
        if is_toothWinding:
            outfile.write('Toothed winding design\tYes\n',is_bold=1,cell_colors=["ORANGE"])
        else:
            outfile.write('Toothed winding design\tNo\n',is_bold=1,cell_colors=["ORANGE"])

########################################################################
# Write "Unit manager" block header lines
def writeHeaderUnitManager(outfile):
    outfile.write('\nUnit manager\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Quantity\tUnit\tUnity function\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('Length\tmm\tul\n',is_bold=0,cell_colors=["ORANGE","GREEN","ORANGE"])
    outfile.write('Area\tmm2\tua\n',is_bold=0,cell_colors=["ORANGE","GREEN","ORANGE"])
    outfile.write('Angle\tdeg\tuv\n',is_bold=0,cell_colors=["ORANGE","GREEN","ORANGE"])
    outfile.write("Unitless\t1\tu1\n",is_bold=0,cell_colors=["ORANGE"])                           # <============ '1

########################################################################
# Write "Reference structural data" block header lines
# Param: part_type: part_type("MAGNET"/"SLOT"), od,id: outer/inner diameters, sn: pole/slot number
def writeHeaderReferenceStructuralData(outfile,part_type,od,id,sn):
    outfile.write('\nReference structural data\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tValue\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('OD_ref\tOuter diameter\tmm\t'+str(od)+'\n',is_bold=0,cell_colors=["ORANGE","ORANGE","GREEN","GREEN"])
    outfile.write('ID_ref\tInner diameter\tmm\t'+str(id)+'\n',is_bold=0,cell_colors=["ORANGE","ORANGE","GREEN","GREEN"])
    if "MAG" in part_type:
        outfile.write("PN_ref\tPole number\t1\t"+str(sn)+"\n",is_bold=0,cell_colors=["ORANGE","ORANGE","ORANGE","GREEN"])    # <============ '1
    else:
        outfile.write("SN_ref\tSlot number\t1\t"+str(sn)+"\n",is_bold=0,cell_colors=["ORANGE","ORANGE","ORANGE","GREEN"])

    # Unused blocks...
    outfile.write('\nReference user parameter\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tValue\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('\nScale factor\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('\nStructural data\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('OD\tOuter diameter\tmm\n',is_bold=1,cell_colors=["ORANGE","ORANGE","GREEN"])
    outfile.write('ID\tInner diameter\tmm\n',is_bold=1,cell_colors=["ORANGE","ORANGE","GREEN"])
    if "MAG" in part_type:
        outfile.write("PN\tPole number\t1\n",is_bold=1,cell_colors=["ORANGE"])                   # <============ '1
    else:
        outfile.write('SN\tSlot number\t1\n',is_bold=1,cell_colors=["ORANGE"])

    outfile.write('\nAdjustment formula\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\n\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('\nUser parameter\t\t\t\tConstraint 1\tConstraint 1\tConstraint 2\tConstraint 2\tConstraint 3\tConstraint 3\n',
                  is_bold=1,cell_colors=["YELLOW","","","","ORANGE"])
    outfile.write('Label\tComment\tUnit\tExpression\tType\tExpression\tType\tExpression\tType\tExpression\n\n',
                  is_bold=1,cell_colors=["ORANGE"])

########################################################################
# Write x,y coordinates of a point (2 lines)
def writePtCoords(outfile,n,x,y):
    outfile.write('X'+n+'\t'+'x-coordinate of P'+n+'\tmm\t'+x+'*ul\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('Y'+n+'\t'+'y-coordinate of P'+n+'\tmm\t'+y+'*ul\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write a point (2 lines)
def writePoints(outfile,n,x,y,visib):
    strn = str(n)
    if visib==1:
        visibility = "Visible"
    elif visib==0:
        visibility = "Invisible"
    elif visib==-1:
        visibility = "No exist"
    else:
        debugPrint("*** ERROR : missing point visibility for "+strn+" point ***\n")

#     outfile.write('P'+strn+'\t'+'x-coordinate\tmm\tX'+strn+'\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
#     outfile.write('\t'+'y-coordinate\tmm\tY'+strn+'\t\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('P'+strn+'\t'+'x-coordinate\tmm\t'+str(x)+'*ul\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('\t'+'y-coordinate\tmm\t'+str(y)+'*ul\t\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write a segment (1 line)
def writeSegmentPoints(outfile,n,p1,p2,visib):
    visibility = "Visible" if visib else "Invisible"
    outfile.write('LINE'+n+'\tSegment\tP'+p1+'\tP'+p2+'\t\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write an arc (1 line)
def writeArcWithCenterPoints(outfile,n,p1,p2,pc,visib):
    visibility = "Visible" if visib else "Invisible"
    outfile.write('LINE'+n+'\tArc\tP'+p1+'\tP'+p2+'\tP'+pc+'\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
    debugPrint(" ** writeArcWithCenterPoints : "+n+" : "+visibility)

########################################################################
# Write Face location (2 lines)
def writeFaceLocation(outfile,x,y,reg,label,explinenum=None,cs_name=None):
    if explinenum and cs_name: # Magnet region
        outfile.write(label+'\tx-coordinate\tmm\t'+str(x)+'*ul\t'+reg+'\tLINE'+str(explinenum)+'\t'+cs_name+'\tDirection\tLocal\t0\n',
                      is_bold=0,cell_colors=["GREEN"],combo="Regions")
    else: # all the other region
        outfile.write(label+'\tx-coordinate\tmm\t'+str(x)+'*ul\t'+reg+'\n',is_bold=0,cell_colors=["GREEN"],combo="Regions")
    outfile.write('\ty-coordinate\tmm\t'+str(y)+'*ul\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write xls file "Internal formula" section
# Param: flux_point_coordinates: [[id1,x1,y1], ...  ]
def writeAllInternalFormulas(outfile,flux_point_coordinates,is_symmetric):
    # Header
    outfile.write('\nInternal formula\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('OR\tOuter radius\tmm\tOD/2\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('IR\tInner radius\tmm\tID/2\n',is_bold=0,cell_colors=["GREEN"])

    if is_symmetric:
        outfile.write('VE\tHalf angle of sector\tdeg\t(180*uv)/SN\n',is_bold=0,cell_colors=["GREEN"])
    else:
        outfile.write('VE\tAngle of sector\tdeg\t(360*uv)/SN\n',is_bold=0,cell_colors=["GREEN"])

    # Write GeomMeshOptions.geomAbsoluteEpsilon value
    gae = GeomMeshOptions[1].geomAbsoluteEpsilon*1000
    outfile.write('GEOM_ABSOLUTE_EPSILON\tGeometric absolute epsilon\tmm\t'+str(gae)+'*ul\n',is_bold=0,cell_colors=["GREEN"])


    # Point coordinates
    nb = len(flux_point_coordinates)
    for coords in flux_point_coordinates:
        n,x,y = coords[0],coords[1],coords[2]
        writePtCoords(outfile,n,x,y)

########################################################################
# Write xls file "Output formula" section with mandatory parameters
def writeOutputFormulas(outfile,part_type,hs=1,ws=1,ho=1,wo=1,wt=1):
    # Header
    outfile.write('\nOutput formula\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\n',is_bold=1,cell_colors=["ORANGE"])
    # Write the mandatory parameters as output formulas
    if part_type.upper().startswith("MAG"):
        outfile.write('TM\tMagnet thickness\tmm\t1.0\n',is_bold=0,cell_colors=["GREEN"])
    else:
        outfile.write('HS\tSlot height\tmm\t'+str(hs)+'*ul\n',is_bold=0,cell_colors=["GREEN"])
        outfile.write('WS\tMean slot width\tmm\t'+str(ws)+'*ul\n',is_bold=0,cell_colors=["GREEN"])
        outfile.write('HO\tHeight of slot opening\tmm\t'+str(ho)+'*ul\n',is_bold=0,cell_colors=["GREEN"])
        outfile.write('WO\tWidth of slot opening\tmm\t'+str(wo)+'*ul\n',is_bold=0,cell_colors=["GREEN"])
        outfile.write('WT\tMean tooth width\tmm\t'+str(wt)+'*ul\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write xls file "Sector point" section
def writeSectorPoints(outfile,inner_or_outer):
    # Header
    outfile.write('\nSector point\tCoordinate type\tPolar\n',is_bold=1,cell_colors=["YELLOW","ORANGE","ORANGE"])
    outfile.write('Label\tComment\tUnit\tExpression\tProperty\n',is_bold=1,cell_colors=["ORANGE"])
    # PSC allways Invisible
    outfile.write('PSC\tRadial coordinate\tmm\t0\tInvisible\n',is_bold=0,cell_colors=["ORANGE"])
    outfile.write('\tAngular coordinate\tdeg\t0\n',is_bold=0,cell_colors=["ORANGE"])
    # write the 4 sector points
    ang = '0' if inner_or_outer=="INNER" else 'VE'
    v = getSectorPointVisibility('S1',inner_or_outer,verbose=1)
    outfile.write('PS1\tRadial coordinate\tmm\tIR\t'+v+'\n',is_bold=0,cell_colors=["ORANGE"])
    outfile.write('\tAngular coordinate\tdeg\t'+ang+'\n',is_bold=0,cell_colors=["ORANGE"])
    v = getSectorPointVisibility('S2',inner_or_outer,verbose=1)
    outfile.write('PS2\tRadial coordinate\tmm\tOR\t'+v+'\n',is_bold=0,cell_colors=["ORANGE"])
    outfile.write('\tAngular coordinate\tdeg\t'+ang+'\n',is_bold=0,cell_colors=["ORANGE"])

    ang = 'VE' if inner_or_outer=="INNER" else '0'
    v = getSectorPointVisibility('S3',inner_or_outer,verbose=1)
    outfile.write('PS3\tRadial coordinate\tmm\tOR\t'+v+'\n',is_bold=0,cell_colors=["ORANGE"])
    outfile.write('\tAngular coordinate\tdeg\t'+ang+'\n',is_bold=0,cell_colors=["ORANGE"])
    v = getSectorPointVisibility('S4',inner_or_outer,verbose=1)
    outfile.write('PS4\tRadial coordinate\tmm\tIR\t'+v+'\n',is_bold=0,cell_colors=["ORANGE"])
    outfile.write('\tAngular coordinate\tdeg\t'+ang+'\n',is_bold=0,cell_colors=["ORANGE"])

########################################################################
# Write xls file "Point" section
def writeAllPoints(outfile,flux_point_coordinates):
    debugPrint("\n*** Start writeAllPoints : \n "+str(flux_point_coordinates).replace('[','').replace('],','\n').replace(']]','\n'))
    # Header
    outfile.write('\nPoint\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tComment\tUnit\tExpression\tProperty\n',is_bold=1,cell_colors=["ORANGE"])
    # Points
    nb = len(flux_point_coordinates)
    for coords in flux_point_coordinates:
        n = coords[0] # id
        x,y = coords[1],coords[2] # x,y
        visib = coords[3] # 1:Visible, 0:Invisible, -1:No exist
        writePoints(outfile,n,x,y,visib)

########################################################################
# Write xls file "Line" section
def writeAllLines(outfile,flux_line_segment_points,flux_line_arc_points):
    # Header
    outfile.write('\nLine\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tType\tStart point\tEnd point\tCenter point\tProperty\n',is_bold=1,cell_colors=["ORANGE"])
    # LineSegments
    nb = len(flux_line_segment_points) + len(flux_line_arc_points)
    for line in flux_line_segment_points:
        n,p1,p2,visib = line[0],line[1],line[2],line[3]
        writeSegmentPoints(outfile,n,p1,p2,visib)

    # LineArc3PTS
    for line in flux_line_arc_points:
        n,p1,p2,pc,visib = line[0],line[1],line[2],line[3],line[4]
        writeArcWithCenterPoints(outfile,n,p1,p2,pc,visib)

########################################################################
# Get the coord.sys name without the comment part (if there is one, eg: from 'XY1 : Systeme de coordonnees cartesien .' => return 'XY1')
# Add the new name to 'used_coord_sys_names'
def getCoordSysName(cs):
    global used_coord_sys_names

    name = cs.name.upper()
    # delete comment (if there is one)  from <name> : <comment>
    if ":" in name:
        name = name[:name.index(':')].strip()

    if name in used_coord_sys_names:
        # create a new name
        i = 1
        ok = False
        while not ok:
            name = 'COORDSYS_'+str(i)
            if not name in used_coord_sys_names:
                ok = True
            else:
                i += 1

    used_coord_sys_names.append(name)

    return name

########################################################################
# Get the global coordinates of the (0,0) and the rotation in the global coord.sys of the CoordSys 'cs'
# ('cs' may be defined in a COORDSYS_1, which is defined in a ... COORDSYS_n ... etc)
# Parameter: cs: Flux CoordSys
# Return: x0_global, y0_global, zRot_global (in String format)
def getCoordSysGlobalCoordinates(cs):

    CoefSys = getCoeff(cs)

    Mat = CoefSys[0:16]
    debugPrint("\n*** getCoordSysGlobalCoordinates :    " + cs.name + "\n\t"+str(Mat))

    #Center of local coord.sys
    cooO = [0,0,0,1]

    xGlobO = Mat[0]*cooO[0]+Mat[4]*cooO[1]+Mat[8]*cooO[2]+Mat[12]*cooO[3]
    yGlobO = Mat[1]*cooO[0]+Mat[5]*cooO[1]+Mat[9]*cooO[2]+Mat[13]*cooO[3]
    zGlobO = Mat[2]*cooO[0]+Mat[6]*cooO[1]+Mat[10]*cooO[2]+Mat[14]*cooO[3]
    debugPrint("    xGlobO = %8.4f, yGlobO = %8.4f, zGlobO = %8.4f " % (xGlobO,yGlobO,zGlobO))

    cooX = [1,0,0,1]

    xGlobX = Mat[0]*cooX[0]+Mat[4]*cooX[1]+Mat[8]*cooX[2]+Mat[12]*cooX[3]
    yGlobX = Mat[1]*cooX[0]+Mat[5]*cooX[1]+Mat[9]*cooX[2]+Mat[13]*cooX[3]
    zGlobX = Mat[2]*cooX[0]+Mat[6]*cooX[1]+Mat[10]*cooX[2]+Mat[14]*cooX[3]
    debugPrint("    xGlobX = %8.4f, yGlobX = %8.4f, zGlobX = %8.4f " % (xGlobX,yGlobX,zGlobX))

    xVect = xGlobX-xGlobO
    yVect = yGlobX-yGlobO
    zVect = zGlobX-zGlobO
    debugPrint("    xVect = %8.4f, yVect = %8.4f, zVect = %8.4f " % (xVect,yVect,zVect))

    orig = [xGlobO,yGlobO,zGlobO]
    #angR = math.acos(xVect)*360.0/(2*math.pi)
    angR = math.atan2(yVect,xVect)*360.0/(2*math.pi)
    debugPrint("    angR = %8.4f  \n" % (angR))

    return str(xGlobO*1000), str(yGlobO*1000), str(angR)


########################################################################
# Write xls file "Polarization coor. system" section.
#   In the macro one CoordSys may be selected several times, XY1 may be selected,
#   though in PartFactory each magnet must has its own coord.sys and the name 'XY1' is forbidden.
#   So we have to create a list of coord.sys names (=> output parameter), but keep x,y,z-rotations.
#   The coord.systems will be created with the global coordinates.
# Param cs_mag: list of Flux CoordSys objects
# Return: coordsys_names (no duplicate, no 'XY1' in the list)
def writeCoordSys(outfile,cs_mag):
    debugPrint("\n*** writeCoordSys : "+str(cs_mag))

    # Evaluate an expression which may contain parameters (get the float value)
    def evaluateExpression(expr):
        try:
            return float(expr)
        except:
            ParameterGeom(name='ForEvalExpression',expression=expr)
            val = ParameterGeom['ForEvalExpression'].value
            ParameterGeom['ForEvalExpression'].delete()
            return val

    cs_type = cs_mag[0].getType().replace('CoordSys','') # Cylindrical or Cartesian
    if cs_type=='Cylindrical' : cs_type = 'Polar' # cs_type = 'Polar' or 'Cartesian'

    outfile.write('\nPolarization coor. system\tCoordinate type\t'+cs_type+'\n',
                  is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tComment\tUnit\tExpression\n',is_bold=1,cell_colors=["ORANGE"])

    coordsys_names = []
    for cs in cs_mag:
        name = getCoordSysName(cs)
        coordsys_names.append(name)

        # Get the global coordinates of (0,0) and the rotation in the global coord.sys
        x,y,rotation = getCoordSysGlobalCoordinates(cs)

        if cs_type == 'Polar':
            outfile.write(name+'\tCenter - Radial coordinate\tmm\t('+x+')*ul\n',is_bold=0,cell_colors=["GREEN"])
            outfile.write('\tCenter - Angular coordinate\tdeg\t('+y+')*uv\n',is_bold=0,cell_colors=["GREEN"])
        else: # 'Cartesian'
            outfile.write(name+'\tCenter - x coordinate\tmm\t('+x+')*ul\n',is_bold=0,cell_colors=["GREEN"])
            outfile.write('\tCenter - y coordinate\tmm\t('+y+')*ul\n',is_bold=0,cell_colors=["GREEN"])
        outfile.write('\tRotation\tdeg\t('+rotation+')*uv\n',is_bold=0,cell_colors=["GREEN"]) # the same for 'Polar' and 'Cartesian'

    return coordsys_names

########################################################################
# Write xls file "Face location" section
# Param: face_location: dict { f1 : [x1,y1,region1], f2 : [x2,y2,region2]  ... }  eg: {'5' : [22.2,11.5,'Magnet'], '3' : [5.0,23.0,'Yoke'], ...}
#        faces_mag: list of magnet faces, eg: [FaceAutomatic[6], FaceAutomatic[5], FaceAutomatic[3]]
#        lines_mag: [linexp1,...] one line for each magnet
#        coordsys_names: coord.sys names for each line in 'lines_mag' (same element number, same order in the three last lists)
def writeAllFaceLocations(outfile,face_location,faces_mag=None,lines_mag=None,coordsys_names=None):
    # Header
    outfile.write('\nFace location\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tComment\tUnit\tExpression\tNature\n',   is_bold=1,cell_colors=["ORANGE"])

    # Counter to index the labels for faces in the same region (eg labels: Magnet1, Magnet2, Yoke1 ... Yoke5, Hole1 ...)
    reg_count = {}  # Region counter: eg: {'Magnet':2, 'Yoke':5, 'Hole':1, ... }
    def getRegCount(reg): # get region counter (last used number)
        if reg in reg_count.keys():
            return reg_count[reg]
        else:
            return 0
    def getNextRegLabel(reg):
        n = getRegCount(reg)+1
        reg_count[reg] = n
        return reg.replace(' ','_')+str(n)

    # write >>>>>
    for f in face_location.keys():
        x,y = face_location[f][0],face_location[f][1]
        reg = face_location[f][2]
        label = getNextRegLabel(reg)
        if reg=="Magnet":
            # The labels must be unique. If a CoordSys name exists with the same string, then add a '_' to the label
            while label.upper() in coordsys_names:
                label = label+'_'

            # get the index of the Magnet 'f' in the list 'faces_mag' (corresponding to the index in the two other arrays)
            debugPrint("Magnet face : "+str(f)+",    faces_mag = "+str(faces_mag))
            for index in range(len(faces_mag)):
                if str(faces_mag[index])==f:
                    break
            expl_line = lines_mag[index]
            cs_name = coordsys_names[index]
            writeFaceLocation(outfile,x,y,reg,label,expl_line,cs_name)
        else:
            writeFaceLocation(outfile,x,y,reg,label)

########################################################################
# Write xls file "Interface gap" and "Dimension" section
def writeInterfaceGapAndDim(outfile):
    outfile.write('\nInterface gap\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\tLine support\n\n',is_bold=1,cell_colors=["ORANGE"])

    outfile.write('\nDimension\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tType\tEnd type\tStart point\tEnd point\tCenter point\tRadius (length)\tAnchor point 1st coor.\tAnchor point 2nd coor.\n',
                  is_bold=1,cell_colors=["ORANGE"])





#>>>>>>>>>>>>>>>>>>>>>>>>> Help window >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
in_batch = session.supervisor.getBatchManager().isActif()
in_batch = True # to turn off help page...
if not in_batch and not debugging:
    from javax.swing import JButton, JFrame, JLabel, ImageIcon, JPanel, JScrollBar, JOptionPane
    from javax import imageio
    from java import io
    try:
        debugPrint("///// display help /////////")
        image_filename = ""
        image_in_macro_path = "CreateFluxMotorOuterSlot.PFM" + os.sep +  "CreateFluxMotorOuterSlot-example.jpg"
        # 1) try to find the image in the project/macro folder
        image_in_project = KernelCommon.getSupervisor().getProjectName() + os.sep + image_in_macro_path
        if os.path.exists(image_in_project):
            image_filename = image_in_project
        else:
            # 2) try to find the image in the INSTALLFLUX /.. MAcros path
            INSTALL = os.environ["INSTALLFLUX"]+ os.path.sep + ".."
            image_in_macrodir  = INSTALL + os.sep + "Extensions" + os.sep + "Macros" + os.sep + "Macros_FluxMotor" + os.sep + image_in_macro_path
            if os.path.exists(image_in_macrodir):
                image_filename = image_in_macrodir
            else:
                raise

        debugPrint("*** image file = "+image_filename+" / exists = "+str(os.path.exists(image_filename)))

        image = imageio.ImageIO.read(io.File(image_filename))
        frame = JFrame('CreateFluxMotorOuterSlot Example of use',
                defaultCloseOperation = JFrame.DISPOSE_ON_CLOSE,
                size = (1220,690))
        label = JLabel(ImageIcon(image))
        label.setHorizontalAlignment(JLabel.RIGHT);
        label.setVerticalAlignment(JLabel.BOTTOM);
        frame.add(label)
        frame.setAlwaysOnTop(True)
        frame.visible = True
    except:
        print "(Cannot display the help-image)"
#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

########################################################################
########################################################################
# The following parameters have been deleted from macro input,
#    and default values used for: magnet=False, inner=False
# .  magnet           Boolean  1  1    True      Magnet = Yes / Slot = No
# .  inner            Boolean  1  1    False     Inner sector = No / Outer = Yes

"""
CreateFluxMotorOuterSlot : creates a FluxMotor part from a Flux project

@param  res_file_name    File     1  1    None      Result Excel file
@param  is_symmetric     Boolean  1  1    True      Symmetrical part?
@param  is_toothwind     Boolean  1  1    False     Toothed winding slot?
@param  faces_yoke       Face     1  ?    None      Yoke faces
@param  faces_coil       Face     1  ?    None      Coil faces
@param  faces_tooth      Face     1  ?    None      Tooth faces
@param  faces_tfoot      Face     1  ?    None      Tooth foot faces
@param  hs               R04      1  1    1.0      HS: slot height (mm)
@param  ws               R04      1  1    1.0      WS: mean slot width (mm)
@param  ho               R04      1  1    1.0      HO: height of slot opening (mm)
@param  wo               R04      1  1    1.0      WO: width of slot opening (mm)
@param  wt               R04      1  1    1.0      WT: mean tooth width (mm)
"""

def CreateFluxMotorOuterSlot(res_file_name,is_symmetric,is_toothwind,faces_yoke,faces_coil,faces_tooth,faces_tfoot,hs,ws,ho,wo,wt):
#
    #==============================================
    # In this macro we treat only outer slots
    inner_or_outer = "OUTER" #if outer else "INNER"
    part_type = "SLOT" #if slot else "MAGNET"
    is_conseq = 0
    #==============================================

    # Region dictionnaire (to class input regions)
    region_dict = {"Coil conductor" : faces_coil,
                   "Yoke"           : faces_yoke,
                   "Tooth"          : faces_tooth,
                   "Tooth foot"     : faces_tfoot} # eg: faces_yoke=[FaceAutomatic[1],FaceAutomatic[3]...]

    debugPrint("*** START MACRO *** ")
    debugPrint("Coil conductor : "+str(faces_coil))
    debugPrint("Yoke : "+str(faces_yoke))
    debugPrint("Tooth : "+str(faces_tooth))
    debugPrint("Tooth foot : "+str(faces_tfoot))

    # 0) Checks:
    #============
    if len(LigneCurve[ALL]):
        raise UserException(dict_msg[50])

    healAndSimplifyAllGeometry()
    buildFaces()

    try:

        # 1) Create result file; accepted extinsions: .txt and .xls  (extinsion par default = '.xls')
        #=======================
        res_file_name = checkFileExt(res_file_name)

        # if existing file => exception (except of setting: overwrite_xls_file = True)
        outfile =None
        checkExistingResultFile(res_file_name)
        debugPrint("\nResult file: "+res_file_name)
        outfile = createResultFile(res_file_name)

        # 2) Checks:
        #============
        checkGeometricalRules() # each line must used by at least one face
        checkSlotParameters(faces_yoke,faces_coil,faces_tooth,faces_tfoot,is_symmetric,is_toothwind,hs,ws,ho,wo,wt)


        # convert Propagated To Standard
        convertPropagatedToStandard(line=LinePropagated[ALL],point=PointPropagated[ALL])
        healAndSimplifyAllGeometry()
        buildFaces()


        # 3) if one seul 'Coil conductor' face => cut into two equal faces
        #===============================================================
        if len(faces_coil)==1:
            faces_coil = cutCoilFace(faces_coil[0],is_symmetric)
            debugPrint("*** coil faces after cut coil : %s" % str(faces_coil))
            # update region_dict
            region_dict["Coil conductor"] = faces_coil

        # 4) Fill internal tables
        #===========================
        flux_point_coordinates = getFluxPointCoordinates()   # [ [n1,x1,y1,visib1], ... ]  coordinates in 'mm'
        flux_line_segment_points = getFluxLineSegmentPoints() # [ [s1,p1,p2], ... ] e.g: [ ['2','10','11'], ... ]
          # arcs: add center points (as "No exist" visibility = -1) to the flux_point_coordinates
        flux_line_arc_points,flux_point_coordinates = getFluxLineArcPoints(flux_point_coordinates) # [ [a1,p1,p2,pc1], ... ]

        # get sector dimensions (ID,OD,SN, teta: represented sector angle in radians, half if sym, whole sector ang if not sym)
        id,od,sn,teta = getSectorDimensions(flux_point_coordinates,is_symmetric)

        # Check if the calculated sector angle and sector number are compatible with the topologie.
        sector_ang = 2*teta if is_symmetric else teta
        checkSectorAngle(sector_ang,sn) # => may launch exception

        # The sector points PSC,PS1...PS5 are created in the xls "Sector point" section, this section must be inchanged.
        # These points are present in the Flux geometry with other ids (ex: PSC is corresponding to Point[1], PS1 to Point[227], etc.)
        # Get the table of the 5 sector points : [ ['PSx', x, y, pt-id1, pt-id2...] ... ] where pt-idn points are the superimposed on PSx.
        sector_points = getPointsOnSectorPoints(flux_point_coordinates,id,od,teta,inner_or_outer)

        # Check if all the 4 sector points (PS1...PS4) are created in the Flux project
        #  if missing sector point => exception
        checkSectors(sector_points,id/2,od/2,teta)

        # The line between PS2 and PS3 must be only one invisible arc
        #  if several lines, or not an arc => exception
        checkShaftOrLaminLine(inner_or_outer,sector_points)

        # Replace the points superimposed by the sector points (in the lines: flux_line_segment_points,flux_line_arc_points)
        flux_line_segment_points = replacePoints(flux_line_segment_points,sector_points)
        flux_line_arc_points = replacePoints(flux_line_arc_points,sector_points)
        # delete the superimposed points (replaced by the sector points) from "flux_point_coordinates"
        flux_point_coordinates = deleteReplacedPoints(flux_point_coordinates,sector_points)

        # Region points:
        face_location = getFacePoints(id,od,teta)
        # add region types in "face_location" dict: before { f1 : [x1,y1]  ... } => after { f1 : [x1,y1,reg]  ... }
        # region_dict : {"Magnet" : [FaceAutomatic[1],FaceAutomatic[3]...], ...}
        face_location = fillRegionTypes(face_location,region_dict)
        if is_toothwind:
            # detect and add the two intercoil faces to the "face_location" dict
            face_location = addIntercoilFaces(face_location,is_symmetric,inner_or_outer,faces_yoke,faces_coil,faces_tooth,faces_tfoot)  #  TODO

        # The magnet edges are allways visible, except at the axis of the symmetry (if sym component)
        #   At the 'teta border' the magnet edges are visible (lines separating 2 poles N/S), but the other
        #   border lines are invisible, that is why we must distinguish magnet lines.
        visible_lines = getVisibleSlotLineIds(region_dict)

        # Set the line visibilities (according to inner/outer position)
        # (for the points: only PS1&PS4/inner sector or PS2&PS3/outer sector are invisible  => writeSectorPoints)
        r_invisible = getInvisibleRadius(inner_or_outer,id,od)
        flux_line_segment_points = setLineVisibilities(flux_point_coordinates,flux_line_segment_points,r_invisible,teta,visible_lines)
        flux_line_arc_points = setLineVisibilities(flux_point_coordinates,flux_line_arc_points,r_invisible,teta,visible_lines,inner_or_outer)
        # Adjust point visibilities (on border segments): point connected to invisible lines => set point invisible (except of PSn)
        flux_point_coordinates = adjustPointVisibilities(flux_point_coordinates,flux_line_segment_points,flux_line_arc_points)

        # To allow more flexibility at the sector borders (put more or less part then the calculated "SN" in the motor, or modify ID,OD,
        # detect the border points, and replace the numerical values by parametrized formulas.
        # eg: we want to have in the xls file     X10	117.309442213     => replaced by   123.35*ul*Cosd(VE)
        #                                         Y10	38.116148329      => replaced by   123.35*ul*Sind(VE)
        flux_point_coordinates = parametrizeSectorBorderPoints(flux_point_coordinates,id,od,sn,teta)


        # 5) Write xls file
        #====================
        writeHeaderFamily(outfile,part_type,inner_or_outer,is_symmetric,is_conseq,is_toothwind)
        writeHeaderUnitManager(outfile)
        writeHeaderReferenceStructuralData(outfile,part_type,od,id,sn)

        writeAllInternalFormulas(outfile,flux_point_coordinates,is_symmetric) # "Internal formula" block
        writeOutputFormulas(outfile,part_type,hs,ws,ho,wo,wt)
        writeSectorPoints(outfile,inner_or_outer)
        writeAllPoints(outfile,flux_point_coordinates) # "Point" block
        writeAllLines(outfile,flux_line_segment_points,flux_line_arc_points) # "Line" block

        # "Face location" block (lines_mag: exploitation lines, cs_mag: list of Flux coord.sys)
        writeAllFaceLocations(outfile,face_location)
        writeInterfaceGapAndDim(outfile)

        used_coord_sys_names = [] # clean global variable

        print "\n*********************************************************"
        print "*  The result is in the "+res_file_name+" file "
        print "*  Sector parameters: Outer diameter = "+str(od)
        print "*                     Inner diameter = "+str(id)
        print "*                     No. slots      = "+str(sn)
        print "*********************************************************\n"

        # Print warning if not all the faces have been identified (there are too small faces in the geometry)
        # The xls file is created, but in the "Face location" block the is at least one missing assignment.
        checkIdentifiedFaces(face_location)

    except:
        raise
    finally:
        if outfile:
            outfile.close()


