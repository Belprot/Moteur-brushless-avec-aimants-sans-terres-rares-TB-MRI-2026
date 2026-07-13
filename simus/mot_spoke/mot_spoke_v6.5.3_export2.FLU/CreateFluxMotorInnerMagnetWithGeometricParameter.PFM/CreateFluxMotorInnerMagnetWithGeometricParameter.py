#! Flux2D 2018.0
import sys
import os
import math
import re
from Flux import *

# Get Flux version, to import the corresponding Excel modul:
#     12.3   => jxl  /  2018.0 => poi  moduls
#     2022.3 => add possibility to import also geometric parameters (PL)
#     2023.1 => better management of unit+better management of arc of circle (PL)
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
debugging = 0           # 1: with prints / 0: without prints
overwrite_xls_file = 0  # 1: overwrite the existing result file / 0: error message if existing file
eps = GeomMeshOptions[1].geomRelativeEpsilon  # coordinate diff tolerence in 'mm'
eps_ang_deg = 0.1       # sector angle tolerance in degrees
eps_ang_rad = eps_ang_deg*math.pi/180.0
#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
print "\n\n****************************************"
print "* Geometric requirements for the correct execution of the 'CreateFluxMotorInnerMagnetwithGeometricParameter' macro:"
print "*   - the sector must be a complete ring section (no slits, neither at the inner and outer arcs, nor at the two straight sides)"
print "*   - aperture angle of the sector must be 180/n (with 'n' = integer, n must be calculated according to the future winding)"
print "*     (The sector may be created with the 'SketchMotorSector.PFM' macro.)"
print "*   - there are 2 mandatory regions: yoke and magnet,"
print "*     all the other (not selected) faces will be assigned to 'Hole' region."
print "*   - if you want to get parameterized center of arc, you need to create the corresponding point *"
print "********************"

# User messages:
dict_msg = {
 1 : "Error: this Excel file name is already used by another file in this folder. Choose another name.",
 2 : "Error: sector border line or the aperture angle of the sector (%s) is incorrect.\nIt must be defined as following: 180/n (with 'n' = integer)",
 3 : "Error: Each magnet has its own exploitation line.\nThe number of exploitation lines must be equal to the number of magnets.",
 4 : "Error: Each magnet has its own local coordinate system.\nThe number of coordinate systems must be equal to the number of magnets.",
 5 : "Error: all the coordinate systems must have the same type (all Cylindrical or all Cartesian).",
 7 : "Error: the Face[%s] cannot be Yoke face and Magnet face at the same time.",

 8 : "Error: incorrect sector border line at the Point[%s].",
 9 : "Error: the Line[%s] on the sector border must be an arc, centered on point (0,0).",
10 : "The sector is not correct: missing point on a sector corner (%s), or point existing out of the detected sector.",
11 : "Error: at the sector sides only segments are accepted (the arc Line[%s] is incorrect).",
12 : "Error: the sector border between Point[%s] and Point[%s] must be made of one single arc.",
13 : "The Line[%s] is not correct. The sector border arcs must be centered on point (0,0).",
14 : "The Point[%s] is a propagated point. You have to convert propagated instances to standard instances by the Sketcher.",
15 : "The Line[%s] is a propagated line. You have to convert propagated instances to standard instances in the Sketcher.",
16 : "The line %s does not exist after simplification of the geometry. Please relaunch the macro.",

50 : "The project contains 'LigneCurve' (CAD) lines.\nPlease, convert them into multi-segments by using the macro function 'BasicSectorExtractor.PFM'",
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
        # All the magnet part regions
        self.mag_regions = ["Magnet","Yoke","Web","Bridge","Pole core","Pole shoe",
                            "Interpole","Hub","Edge","Hole","Slit","Cooling hole",
                            "Mechanical device","Ferromagnetic wedge"]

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
        self.sheet1 = self.wb.createSheet("Magnet")
        self.row_counter = 0

        # dictionnaire of CellStyles {'boldORnormal_colorindex' : CellStyle}
        self.dict_cellStyles = {}

        # For the region combo boxes:
        #   data validation constraint for region combo box data
        self.dvConstraint = DVConstraint.createExplicitListConstraint(self.mag_regions)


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


    # Create a combo box with the magnet regions at the cell at 'row' and 'col'
    def setMagnetRegionCombo(self,row,col):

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
            if d.strip() in self.mag_regions:
                self.setMagnetRegionCombo(self.row_counter,5)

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
# Check the macro (list) parameters
# Parameter: faces_yoke,faces_mag: lists of yoke and magnet faces
#            lines_mag,cs_mag: lists of polarization lines ans coord.sys
def checkMacroParameters(faces_yoke,faces_mag,lines_mag,cs_mag):
    # check magnet number=expoitation line number
    if len(faces_mag)!=len(lines_mag):
        # exception: "Error: Each magnet has its own exploitation line.\nThe number of the exploitation  lines must be equal to the number of the magnets."
        raise UserException(dict_msg[3])
    # check magnet number=coord.system number
    if len(faces_mag)!=len(cs_mag):
        #exception: "Error: Each magnet has its own local coordinate system.\nThe number of the coordinate systems must be equal to the number of the magnets."
        raise UserException(dict_msg[4])
    # check coord sys: all must be have the same type (Cylindrical/Cartesian)
    cs_type = cs_mag[0].getType()
    for cs in cs_mag:
        if cs.getType()!=cs_type:
            #exception: "Error: all the coordinate systems must have the same type (all Cylindrical or all Cartesian)."
            raise UserException(dict_msg[5])
    # check yoke faces != magnet faces
    for fy in faces_yoke:
        for fm in faces_mag:
            if str(fy)==str(fm):
                # exception: "Error: the Face[%s] can not be Yoke face and Magnet face at the same time."
                raise UserException(dict_msg[7] % str(fm))

    # check if there are propagated instances
    healAndSimplifyAllGeometry()

    # If one (or more) line of "lines_mag" have been simplified => does not exist => will make error
    # Check if all the "lines_mag" existe after the healing of the geometry:
    all_lines = Line[ALL]
    for lin in lines_mag:
        if not lin in all_lines:
            # exception 16: "The line %s does not exist after simplification of the geometry. Please relaunch the macro."
            raise UserException(dict_msg[16] % str(lin))

    convertPropagatedToStandard(line=LinePropagated[ALL],point=PointPropagated[ALL])
    for p in Point[ALL]:
        if p.getType() == "PointPropagated":
            # exception: 14 : "The Point[%s] is a propagated point. You have to convert propagated instances to standard instances by the Sketcher.",
            raise UserException(dict_msg[14] % str(p))
    for lin in Line[ALL]:
        if lin.getType() == "LinePropagated":
            # exception: "The Line[%s] is a propagated line. You have to convert propagated instances to standard instances by the Sketcher."
            raise UserException(dict_msg[15] % str(lin))


########################################################################
# Check if the calculated sector angle and sector number are compatible with the topologie.
#   (sector angle*sn must be equal to 180°  where 'sn' is an even value)
# param: ang: whole sector angle in radians
#        sn: sector numbers
# Raise UserException if error detected
def checkSectorAngle(ang,sn):

    if sn%2 != 0:
        # "Error: sector border line or the aperture angle of the sector (%s) is incorrect.\nIt must be defined as following: 180/n (with 'n' = integer)"
        raise UserException(dict_msg[2] % str(360.0/sn))

    # Check for pole angle: 2*pi/ang must be even (at first: integer)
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
            try:
               X=p.uvw[0]
               Y=p.uvw[1]
            except:
               X=str(p.uvwR08[0])
               Y=str(p.uvwR08[1])
            # check type of coordinate
            A=p.coordSys.type()
            if "Cart" in A:
               coordType="Cartesian"
               coordTypen=1
               [X,Y]=manageCoordsUnit(X,Y,coordTypen)
            else : 
               coordType="Polar"
               coordTypen=2
               [X,Y]=manageCoordsUnit(X,Y,coordTypen)
               # add angle to the angle part
               addAngle=manageAngle(p.coordSys.rotationAngles.angleZ)
               Y=Y+'+('+addAngle+')'
            debugPrint("  "+ptnum+' : '+x+', '+y+'  -  visib = '+str(visib))
            tab_ptnum_x_y_visib.append([ptnum,x,y,visib,coordType,X,Y])
    return tab_ptnum_x_y_visib

#######################################################################
# add units for cos or sin function in formula
# cos(45)  -> cos(45*uv)
# return X and Y coordinates formula depending on rotorType (1 cartesian, 2 polar)
def manageCoordsUnit(X,Y,coordType):
    # CoordType = 1 for cartesian, 2 for polar
    debugPrint("\n*** manageCoordsUnit ***")
    #print "initial data ",X," ",Y
    functionList=['Cosd','Sind','Tand','Cos','Sin','Tan']
    nFunction = 0
    # for fct in functionList:
       # # case of x coordinate
       # stopX=0
       # if fct in str(X):
           # nFunction=nFunction+1
           # #print 'fct ',fct
           # A=str(X).split(fct)
           # A[0]=manageUnitmm(A[0])
           # B=A[1].replace('(','')
           # C=B.replace(')','')
           # operatorList=['+','-','/','*']
           # for optr in operatorList :
               # if optr in C:
                   # D=C.split(optr)
                   # D0=manageAngle(D[0])  
                   # D1=manageAngle(D[1])
                   # # for FluxMotor keep only Cos and not Cosd
                   # if fct == 'Cosd':
                      # fct='Cos'
                   # if fct == 'Sind':
                      # fct= 'Sin'
                   # if fct == 'Tand':
                      # fct= 'Tan'
                   # x= A[0]+fct+'('+D0+optr+D1+')'
                   # stopX=1
           # if stopX ==1 :
                # # exit the loop if one function has been found
                # break
           # if isFloat(C) == True:
              # # hypothesis this is a number with degree unit
              # C=C+'*uv'
           # if fct =='Cosd' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Cos'
              # x=A[0]+fct+'('+C+')'
              # break
           # if fct =='Sind' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Sin'
              # x=A[0]+fct+'('+C+')'
              # break
           # if fct =='Tand' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Tan'
              # x=A[0]+fct+'('+C+')'
              # break
       # else:
            # x = X
    if nFunction == 0:
         # check value if no cos/sin/tan function is in the formula
         x=manageUnitmm(X)
    #print "in manageCoordsUnit   x=",x,"  nFunction = ",nFunction
    nFunction = 0
    # for fct in functionList:
       # # case of Y coordinate
       # stopY=0
       # if fct in str(Y):
           # nFunction=nFunction+1
           # #print 'fct ',fct
           # A=str(Y).split(fct)
           # B=A[1].replace('(','')
           # C=B.replace(')','')
           # operatorList=['+','-','/','*']
           # for optr in operatorList :
               # if optr in C:
                   # D=C.split(optr)
                   # if coordType == 1:
                       # # cartesian Y coordinate
                       # D0 = manageUnitmm(D[0])
                   # else:
                       # # polar coorfinate
                       # D0=manageAngle(D[0])  
                   # D1=manageAngle(D[1])
                   # if fct == 'Cosd':
                      # fct='Cos'
                   # if fct == 'Sind':
                      # fct= 'Sin'
                   # if fct == 'Tand':
                      # fct= 'Tan'
                   # y= A[0]+fct+'('+D0+optr+D1+')'
                   # stopY=1
           # if stopY == 1 :
                # # exit the loop if one function has been found
                # break
           # if isFloat(C) == True:
              # # hypothesis this is a number with degree unit
              # C=C+'*uv'
           # if fct =='Cosd' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Cos'
              # y=A[0]+fct+'('+C+')'
              # break
           # if fct =='Sind' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Sin'
              # y=A[0]+fct+'('+C+')'
              # break
           # if fct =='Tand' :
              # # for FluxMotor replace Cosd by Cos
              # fct = 'Tan'
              # y=A[0]+fct+'('+C+')'
              # break
       # else:
            # y = Y

    if nFunction == 0:
         # check value if no cos/sin/tan function is in the formula
         if coordType ==1:
            # Cartesian
            y = manageUnitmm(Y)
         else:
            y = manageAngle(Y)
    #print " in manageCoordsUnit  x ",x,"  y  ",y
    return [str(x),str(y)]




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
# Check Point Center is already existing (goal is to take the coordinate which may be parameterized)
# X1, Y1, are coordinates
# EPS is an epsilon value to use
# return: [ [res,pointNumber] ] where res is equal to 'TRUE' or 'FALSE' and pointNumber is the point number
########################################################################


def checkPointCenterExisting(X1,Y1,EPS):
   # check if point is already existing
   #print "in CheckPointCenterExisting  X1 ",X1,"  Y1 ",Y1, "EPS ",EPS
   P1=Point.selectByCoordinates(coordinates=[X1, Y1] , coordSys=CoordSys['XY1'])
   #P1.type()
   X2=P1.globalCoordinates[0]*1000
   Y2=P1.globalCoordinates[1]*1000
   #print "X2 ",X1,"Y2 ",Y2
   if abs(X2-X1)<5*EPS and abs(Y2-Y1)<5*EPS :
      res='TRUE'
      pointNumber=P1.getUid()
   else:
      res='FALSE'
      pointNumber=0
      #print str([res,pointNumber])
   return [res,pointNumber]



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
        # if the name "pc" exists => modify (add "_1", because name must end by a letter or a digit)
        modified = 1
        while modified:
            modified = 0
            for item in tab_ptnum_x_y_visib:
                if item[0]==pc:
                    pc += "_1"
                    modified = 1
                    break

        # Check if center point is already existing and take its coordinates (assuming it has been defined only in XY1 coordinate system)
        [res,pointNumber]=checkPointCenterExisting(xcenter,ycenter,eps)
        if res=='TRUE' :
           xCenter=Point[pointNumber].uvw[0]
           yCenter=Point[pointNumber].uvw[1]
           #print "xCenter ",xCenter,"  yCenter ",yCenter
           tab_ptnum_x_y_visib.append([pc,str(xcenter),str(ycenter),-1,"Cartesian",str(xCenter),str(yCenter)])
           debugPrint("  ** "+str([pc,str(xcenter),str(ycenter),-1,"Cartesian",str(xCenter),str(yCenter)]))
        else:
           # add center point with visibility=-1 => "No exist"
           tab_ptnum_x_y_visib.append([pc,str(xcenter),str(ycenter),-1,"Cartesian",str(xcenter),str(ycenter)])
           debugPrint("  ** "+str([pc,str(xcenter),str(ycenter),-1,"Cartesian",str(xcenter),str(ycenter)]))

        # si normal== -1  =>  inverse pt1 & pt2
        if normal>0:
            tab_linenum_p1_p2_pc.append([linenum,pt1,pt2,pc])
        else:
            tab_linenum_p1_p2_pc.append([linenum,pt2,pt1,pc])
    #print " getFluxLineArcPoints 1",str(tab_linenum_p1_p2_pc)
    #print str(tab_ptnum_x_y_visib)

    #=========================
    for line in Line[ALL]:
        coeff = getCoeff(line)[0]
        if coeff==2.0:
            treatArc(line)
    #print " getFluxLineArcPoints 2",str(tab_linenum_p1_p2_pc)
    #print str(tab_ptnum_x_y_visib)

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
    #print tab_coords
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
#        visib_mag_lines: magnet edges to set visible
#        inner_or_outer: "INNER"/"OUTER" or None=not an arc (=> border segment => allways invisible)
# Return: line_points (I/O)
def setLineVisibilities(point_coordinates,line_points,r_invisible,teta,visib_mag_lines,inner_or_outer=None):

    def isInvisibleBorderLine(pt1,pt2,inner_or_outer):
        if not inner_or_outer: # None => border segment => "Invisible"
            return 1
        elif inner_or_outer=="INNER": # inner arc (between 'S1' and 'S4') invisible
            return (pt1 in ['S1','S4'] and pt2 in ['S1','S4'])
        elif inner_or_outer=="OUTER": # outer arc (between 'S2' and 'S3') invisible
            return (pt1 in ['S2','S3'] and pt2 in ['S2','S3'])
        else:
            debugPrint("\n\t***** ERROR in isInvisibleBorderLine *****\n")

    debugPrint("\n*** setLineVisibilities ***    teta = "+str(teta*180.0/math.pi))
    debugPrint("\npoint_coordinates:"+str(point_coordinates)+"\n")
    debugPrint("\nline_points:"+str(line_points)+"\n")
    for line in line_points:
        line_id = line[0]
        if line_id in visib_mag_lines:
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
        if v: # visible point: must be set invisible (if connected only to invisible lines)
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
# Get a dict with face number (str), x,y coordinates and type of coordinate (1 cart, 2 polar) for each face : { n1 : [x1,y1,1 or 2]  ... }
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
                    # wrong ? d = abs(x-m*y+p1x-p1y)/sqrt(1+m*m)
                    d = abs(-(p1x-x)*m+p1y-y)/sqrt(1+m*m)
                    #print "in isPointOnSegement ",m,d,eps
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

    # For each point of a list find out the one with shortest length for formula describing x and y coordinates
    def checkShortestPointFormula(PointList):
    # Check shortest formula
       minXYALL=83
       index=-1
       i=0
       
       for point in PointList:
          # circle center points must not be used (center: nature='NO_EXIST')
          if isFaceBorderPoint(point):

             try:
                nX=len(point.uvw[0])
                nY=len(point.uvw[1])
             except:
                # in case of PointCoordinateR08
                nX=len(str(point.uvwR08[0]))
                nY=len(str(point.uvwR08[1]))
             maxnXY=max(nX,nY)
             #print "i ",i,"  uvw ",point.uvw,  "maxnXY ",maxnXY
             if maxnXY < minXYALL :
                minXYALL=maxnXY
                index=i
                #debugPrint("index "+str(index))
             i=i+1
       #print PointList[index].uvw," index ",index
       return PointList[index]



    # For each faces: calculate the centroid point coordinates (x,y), select a face by its coordinates (f1),
    #  and if the point is inside of the sector, put in "dict_face_points" =>  dict_face_points[f1] = [x, y]
    # def initByFaceCentroids():
        # debugPrint("\n*** initByFaceCentroids ***")
        # for f in Face[ALL]:
            # points = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',
                                            # entities=Face[str(f)]) # =>  [PointCoordinates[49], PointCoordinates[51]]
            # n = len(points) # number of points
            # if n<3:
                # break
            # xsum = ysum = ptnumber = 0 # init centroid
            # for p in points:
                # # circle center points must not be used (center: nature='NO_EXIST')
                # if isFaceBorderPoint(p):
                    # xsum += p.globalCoordinates[0] # in 'm'
                    # ysum += p.globalCoordinates[1]
                    # ptnumber += 1 # point counter
            # # centroid coordinates (=> mm)
            # x,y = xsum/ptnumber*1000, ysum/ptnumber*1000
            # # select face by calculated centroid
            # f1 = Face.selectByCoordinates(coordinates=[x, y])
            # debugPrint("  orig.face: "+str(f)+", result face: "+str(f1)+",   x = "+str(x)+", y = "+str(y))
            # # if the point is in the sector and the face is not yet in the dict => add the face to 'dict_face_points'
            # if isInTheSection(x,y):
                # if not str(f1) in dict_face_points.keys():
                    # dict_face_points[str(f1)] = [x, y]
                    # debugPrint("   ... put in 'dict_face_points'")


    def checkPointFaceSelection(xy,f,pointCoordSys):
    # find out right point to find the chosen face
       face=Face.selectByCoordinates(coordinates=xy, coordSys=pointCoordSys)
       #print "in checkPointFaceSelection",xy,f,face
       if face == f:
          return True
       else:
          return False

    def initByFaceCentroids():
            debugPrint("\n*** initByFaceCentroids ***")
            EPS=float(10000*eps)
            EPSA=float(100000*eps)
            debugPrint("EPS = "+str(EPS)+"  EPSA "+str(EPSA))
            for f in Face[ALL]:
                points = Point.selectByRelation(formule='inv.Line.extrema inv.Face.edge',
                                                entities=Face[str(f)]) # =>  [PointCoordinates[49], PointCoordinates[51]]
                n = len(points) # number of points
                if n<2:
                    break

                PointOK=checkShortestPointFormula(points)
                #print "_______________face ",f,"   Point ",PointOK,"  ",PointOK.uvw

                # findout point for face
                x = float(PointOK.globalCoordinates[0])*1000
                y = float(PointOK.globalCoordinates[1])*1000
                R= sqrt(x*x + y*y)
                Theta=math.atan2(y,x)*180/math.pi
                pointCoordSys=PointOK.coordSys
                # PL
                A=PointOK.coordSys.type()
                if "CoordSysCart" in A:
                   coordType=1
                else : 
                   coordType=2
                try:
                   xFormula=PointOK.uvw[0]
                   yFormula=PointOK.uvw[1]
                except:
                   # in case of PointCoordinateR08
                   xFormula=str(PointOK.uvwR08[0])
                   yFormula=str(PointOK.uvwR08[1])
                #print "xy, ... ",x,y,R,Theta,coordType
                #XY=[[x,y+EPSA],[x+EPS,y+EPSA],[x+EPS,y],[x+EPS,y-EPSA],[x,y-EPSA],[x-EPS,y-EPSA],[x-EPS,y],[x-EPS,y+EPSA]]
                if coordType == 1 :
                    # Cartesian point
                    #XY=[[xFormula-EPS,yFormula+EPS],[xFormula+EPS,yFormula+EPS],[xFormula+EPS,yFormula],[xFormula+EPS,yFormula-EPS],[xFormula,yFormula-EPS],[xFormula-EPS,yFormula-EPS],[xFormula-EPS,yFormula],[xFormula,yFormula+EPS]]
                    #print "Cartesian point  before XY definition",xFormula,yFormula
                    #print x-EPS,[x-EPS,y+EPS],[[x-EPS,y+EPS],[x+EPS,y+EPS]]
                    XY=[[x-EPS,y+EPS],[x+EPS,y+EPS],[x+EPS,y-EPS],[x+EPS,y],[x,y-EPS],[x-EPS,y-EPS],[x-EPS,y],[x,y+EPS]]
                    #XY=[[x-EPS,y+EPS],[x+EPS,y+EPS],[x+EPS,y],[x+EPS,y-EPS],[x,y-EPS],[x-EPS,y-EPS],[x-EPS,y],[x,y+EPS]]
                    #print XY
                    [xFormula,yFormula]=manageCoordsUnit(xFormula,yFormula,coordType)
                    #print "in initbyCentroids ******************* ",xFormula,yFormula
                    XYFormula=[[xFormula+'-EPS',yFormula+'+EPS',1],[xFormula+'+EPS',yFormula+'+EPS',1],[xFormula+'+EPS',yFormula+'-EPS',1],[xFormula+'+EPS',yFormula,1],[xFormula,yFormula+'-EPS',1],[xFormula+'-EPS',yFormula+'-EPS',1],[xFormula+'-EPS',yFormula,1],[xFormula,yFormula+'+EPS',1]]
                else :
                    # Polar
                    [xFormula,yFormula]=manageCoordsUnit(xFormula,yFormula,coordType)
                    #yFormula=manageAngle(yFormula)
                    # Beware the test on points will be done with float values and not formula
                    #print "R EPS Theta EPSA math.cos(Theta) ",R,EPS,Theta,EPSA,math.cos(Theta),math.cos(Theta*math.pi/180.)
                    x1=(R-EPS)*math.cos((Theta+EPSA)*math.pi/180.)
                    y1=(R-EPS)*math.sin((Theta+EPSA)*math.pi/180.)
                    x2=(R+EPS)*math.cos((Theta+EPSA)*math.pi/180.)
                    y2=(R+EPS)*math.sin((Theta+EPSA)*math.pi/180.)
                    x3=(R+EPS)*math.cos((Theta-EPSA)*math.pi/180.)
                    y3=(R+EPS)*math.sin((Theta-EPSA)*math.pi/180.)
                    x4=(R-EPS)*math.cos((Theta-EPSA)*math.pi/180.)
                    y4=(R-EPS)*math.sin((Theta-EPSA)*math.pi/180.)
                    x5=(R+EPS)*math.cos(Theta*math.pi/180.)
                    y5=(R+EPS)*math.sin(Theta*math.pi/180.)
                    x6=(R)*math.cos((Theta-EPSA)*math.pi/180.)
                    y6=(R)*math.sin((Theta-EPSA)*math.pi/180.)
                    x7=(R-EPS)*math.cos(Theta*math.pi/180.)
                    y7=(R-EPS)*math.sin(Theta*math.pi/180.)
                    x8=(R)*math.cos((Theta+EPSA)*math.pi/180.)
                    y8=(R)*math.sin((Theta+EPSA)*math.pi/180.)
                    XY=[[x1,y1],[x2,y2],[x3,y3],[x4,y4],[x5,y5],[x6,y6],[x7,y7],[x8,y8]]
                    # in formula angle, you need to do a shift angle due to initial polar coordinate system rotation (in angleZ)
                    addAngle='('+manageAngle(str(pointCoordSys.rotationAngles.angleZ))+')'
                    #XYFormula=[[xFormula+'-EPS',yFormula+'+EPSA-('+addAngle+')'],[xFormula+'+EPS',yFormula+'+EPSA-('+addAngle+')'],[xFormula+'+EPS',yFormula+'-('+addAngle+')'],[xFormula+'+EPS',yFormula+'-EPSA-('+addAngle+')'],[xFormula,yFormula+'-EPSA-('+addAngle+')'],[xFormula+'-EPS',yFormula+'-EPSA-('+addAngle+')'],[xFormula+'-EPS',yFormula+'-('+addAngle+')'],[xFormula,yFormula+'+EPSA-('+addAngle+')']]
                    XYFormula=[[xFormula+'-EPS',yFormula+'+EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+'+EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+'-EPSA+'+addAngle,2],[xFormula+'-EPS',yFormula+'-EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+addAngle,2],[xFormula,yFormula+'-EPSA+'+addAngle,2],[xFormula+'-EPS',yFormula+'+'+addAngle,2],[xFormula,yFormula+'+EPSA+'+addAngle,2]]
                    # use only main coordinate system
                    pointCoordSys=CoordSys['XY1']
                    #print "\nin initbyCentroids *******polar******* ",xFormula,yFormula,"  R  Theta ",R,Theta,"\n"
                result=[]
                for xy in XY:
                   YesNo=checkPointFaceSelection(xy,f,pointCoordSys)
                   if YesNo == True :
                       # point is on right face
                       # Check if point is in the sector
                       if isInTheSection(xy[0],xy[1]):
                           # valid point
                           result.append(1)
                       else:
                           #print 'point not in sector'
                           result.append(0)
                   else:
                      result.append(0)
                #print result
                i=0
                # add *ul or *uv for direct values
                #print "before xy ",xFormula," ",yFormula, coordType
                try :
                   xFormula=str(float(xFormula))+'*ul'
                except :
                   pass
                if coordType == 1 :
                    # Cartesian point
                    try :
                        yFormula=str(float(yFormula))+'*ul'
                    except :
                        pass
                    #print "after xy ",xFormula," ",yFormula
                    XYFormula=[[xFormula+'-EPS',yFormula+'+EPS',coordType],[xFormula+'+EPS',yFormula+'+EPS',coordType],[xFormula+'+EPS',yFormula+'-EPS',coordType],[xFormula+'+EPS',yFormula,coordType],[xFormula,yFormula+'-EPS',coordType],[xFormula+'-EPS',yFormula+'-EPS',coordType],[xFormula+'-EPS',yFormula,coordType],[xFormula,yFormula+'+EPS',coordType]]
                else :
                    # Polar
                    try :
                        yFormula=str(float(yFormula))+'*uv'
                    except :
                        pass
                    #print "after xy ",xFormula," ",yFormula
                    #XYFormula=[[xFormula+'-EPS',yFormula+'+EPSA',coordType],[xFormula+'+EPS',yFormula+'+EPSA',coordType],[xFormula+'+EPS',yFormula,coordType],[xFormula+'+EPS',yFormula+'-EPSA',coordType],[xFormula,yFormula+'-EPSA',coordType],[xFormula+'-EPS',yFormula+'-EPSA',coordType],[xFormula+'-EPS',yFormula,coordType],[xFormula,yFormula+'+EPSA',coordType]]
                    #XYFormula=[[xFormula+'-EPS',yFormula+'+EPSA-('+addAngle+')'],[xFormula+'+EPS',yFormula+'+EPSA-('+addAngle+')'],[xFormula+'+EPS',yFormula+'-('+addAngle+')'],[xFormula+'+EPS',yFormula+'-EPSA-('+addAngle+')'],[xFormula,yFormula+'-EPSA-('+addAngle+')'],[xFormula+'-EPS',yFormula+'-EPSA-('+addAngle+')'],[xFormula+'-EPS',yFormula+'-('+addAngle+')'],[xFormula,yFormula+'+EPSA-('+addAngle+')']]
                    XYFormula=[[xFormula+'-EPS',yFormula+'+EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+'+EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+'-EPSA+'+addAngle,2],[xFormula+'-EPS',yFormula+'-EPSA+'+addAngle,2],[xFormula+'+EPS',yFormula+addAngle,2],[xFormula,yFormula+'-EPSA+'+addAngle,2],[xFormula+'-EPS',yFormula+'+'+addAngle,2],[xFormula,yFormula+'+EPSA+'+addAngle,2]]
                index = 0
                for val in result:
                   if val==1 :
                      # Check if point is on a line
                      x=XY[index][0]
                      y=XY[index][1]
                      #print index,"Check on lines ",x,y
                      if isPointOnSegment(x,y):
                         #point is on the line
                         #print "point not accepted ",index," ",float(XY[index][0]), float(XY[index][1])
                         pass
                         #break
                      else:
                         # point is OK
                         if not str(f) in dict_face_points.keys():
                            dict_face_points[str(f)] = XYFormula[index]
                            #print "initByFaceCentroids  face ",f,"  point ",XYFormula[index]
                   index = index + 1
                #print dict_face_points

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
                            X=str(x)+'*ul'
                            Y=str(y)+'*ul'
                            debugPrint("found="+str(found)+",  face ="+str(X)+",    x= "+str(X)+"  y= "+str(Y))
                            print "  found %s of %s ..." % (str(found),str(nb_faces))
                            dict_face_points[str(f)] = [X, Y,1]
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
def writeHeaderReferenceStructuralData(outfile,part_type,od,id,sn,is_conseq):
    outfile.write('\nReference structural data\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tValue\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('OD_ref\tOuter diameter\tmm\t'+str(od)+'\n',is_bold=0,cell_colors=["ORANGE","ORANGE","GREEN","GREEN"])
    outfile.write('ID_ref\tInner diameter\tmm\t'+str(id)+'\n',is_bold=0,cell_colors=["ORANGE","ORANGE","GREEN","GREEN"])
    if "MAG" in part_type:
        if is_conseq:
            outfile.write("PN_ref\tPole number\t1\t"+str(2*sn)+"\n",is_bold=0,cell_colors=["ORANGE","ORANGE","ORANGE","GREEN"])    # <============ '1
        else:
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

    # build list of all parameters
    listAllParameters=[]
    listFullnameALLParameters=ParameterGeom[ALL].name
    for name_i in listFullnameALLParameters:
        listAllParameters.append(name_i.split()[0])
    # print "list of ALL parameters ",listAllParameters       

    # rename parameters which needs it
    for param_i in ParameterGeom[ALL]:
       # modify parameter name starting with __ (they are not allowed by FluxMotor)
       extension=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y,','Z','0','1','2','3','4','5','6','7','8','9']
       name = param_i.name.split()[0]
       if name[0] == '_' :
           if name[(-len(name)+1):] not in listAllParameters:
               #modify name
               ParameterGeom[name].name=name[(-len(name)+1):]
           else:
               for ext_i in extension:
                   if name[(-len(name)+1):]+ext_i not in listAllParameters:
                       #modify name
                       ParameterGeom[name].name=name[(-len(name)+1):]+ext_i
                       break

    [userFormulalistName,internalFormulaListName]=createListofUsedParameters()
    #print userFormulalistName,internalFormulaListName
    listAllParameters=reOrderListofParameters(userFormulalistName)


    #write one line for each parameter
    for param_i in listAllParameters:
       debugPrint(param_i.name.split())

       # manage unit (if degree or without unity))
       if len(param_i.name.split())>1 :
          A=param_i.name.split()[2]
       else:
          A=' '
       debugPrint(str(A))   
       if ('degree' or 'Degree') in A:
          # Case of degree  
          outfile.write(param_i.name.split()[0]+'\t \tdeg\t'+param_i.expression+'\n',is_bold=1,cell_colors=["GREEN","GREEN","GREEN","GREEN"])
          
       else:
          if '1' == A:
             # case of no unit (not mm nor deg unit)
             outfile.write(param_i.name.split()[0]+'\t \t1\t'+param_i.expression+'\n',is_bold=1,cell_colors=["GREEN","GREEN","GREEN","GREEN"])
          else:
             outfile.write(param_i.name.split()[0]+'\t \tmm\t'+param_i.expression+'\n',is_bold=1,cell_colors=["GREEN","GREEN","GREEN","GREEN"])


########################################################################
# Write x,y coordinates of a point (2 lines)
def writePtCoords(outfile,n,x,y):
    outfile.write('X'+n+'\t'+'x-coordinate of P'+n+'\tmm\t'+x+'*ul\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('Y'+n+'\t'+'y-coordinate of P'+n+'\tmm\t'+y+'*ul\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write a point (2 lines)
def writePoints(outfile,n,x,y,visib):
    #print" in writePoints ",n,x,y,visib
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
    if visib==1:
       # cylindrical coordinate
       outfile.write('P'+strn+'\t'+'x-coordinate\tmm\t'+str(x)+'\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
       outfile.write('\t'+'y-coordinate\tmm\t'+str(y)+'\t\n',is_bold=0,cell_colors=["GREEN"])
    else:
       if isFloat(x):
          outfile.write('P'+strn+'\t'+'x-coordinate\tmm\t'+str(x)+'*ul\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
       else:
          outfile.write('P'+strn+'\t'+'x-coordinate\tmm\t'+str(x)+'\t'+visibility+'\n',is_bold=0,cell_colors=["GREEN"])
       if isFloat(y):
          outfile.write('\t'+'y-coordinate\tmm\t'+str(y)+'*ul\t\n',is_bold=0,cell_colors=["GREEN"])
       else :
          outfile.write('\t'+'y-coordinate\tmm\t'+str(y)+'\t\n',is_bold=0,cell_colors=["GREEN"])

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
def writeFaceLocation(outfile,x,y,typeCoord,reg,label,explinenum=None,cs_name=None):
    #print "In writeFaceLocation ",x,y,typeCoord
    if explinenum and cs_name: # Magnet region
        if typeCoord == 1 :
           outfile.write(label+'\tx-coordinate\tmm\t'+str(x)+'\t'+reg+'\tLINE'+str(explinenum)+'\t'+cs_name+'\tDirection\tLocal\t0\n',
                         is_bold=0,cell_colors=["GREEN"],combo="Regions")
           outfile.write('\ty-coordinate\tmm\t'+str(y)+'\n',is_bold=0,cell_colors=["GREEN"])
        else:
           #case of Polar coordinate system
           outfile.write(label+'\tx-coordinate\tmm\t('+str(x)+')*Cos('+str(y)+')\t'+reg+'\tLINE'+str(explinenum)+'\t'+cs_name+'\tDirection\tLocal\t0\n',is_bold=0,cell_colors=["GREEN"])
           outfile.write('\ty-coordinate\tmm\t('+str(x)+')*Sin('+str(y)+')'+'\n',is_bold=0,cell_colors=["GREEN"])
    else: # all the other region
        if typeCoord == 1 :
           outfile.write(label+'\tx-coordinate\tmm\t'+str(x)+'\t'+reg+'\n',is_bold=0,cell_colors=["GREEN"],combo="Regions")
           outfile.write('\ty-coordinate\tmm\t'+str(y)+'\n',is_bold=0,cell_colors=["GREEN"])
        else:
           outfile.write(label+'\tx-coordinate\tmm\t('+str(x)+')*Cos('+str(y)+')\t'+reg+'\n',is_bold=0,cell_colors=["GREEN"],combo="Regions")
           outfile.write('\ty-coordinate\tmm\t('+str(x)+')*Sin('+str(y)+')'+'\n',is_bold=0,cell_colors=["GREEN"])

########################################################################
# Write xls file "Internal formula" section
# Param: flux_point_coordinates: [[id1,x1,y1], ...  ]
def writeAllInternalFormulas(outfile,flux_point_coordinates,is_symmetric,is_conseq):
    # Header
    outfile.write('\nInternal formula\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\n',is_bold=1,cell_colors=["ORANGE"])
    outfile.write('OR\tOuter radius\tmm\tOD/2\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('IR\tInner radius\tmm\tID/2\n',is_bold=0,cell_colors=["GREEN"])

    if is_symmetric:
        if is_conseq:
            outfile.write('VE\tHalf angle of sector\tdeg\t(180*uv)/PN*2\n',is_bold=0,cell_colors=["GREEN"])
        else:
            outfile.write('VE\tHalf angle of sector\tdeg\t(180*uv)/PN\n',is_bold=0,cell_colors=["GREEN"])
    else:
        if is_conseq:
            outfile.write('VE\tAngle of sector\tdeg\t(360*uv)/PN*2\n',is_bold=0,cell_colors=["GREEN"])
        else:
            outfile.write('VE\tAngle of sector\tdeg\t(360*uv)/PN\n',is_bold=0,cell_colors=["GREEN"])

    # Write GeomMeshOptions.geomAbsoluteEpsilon value
    gae = GeomMeshOptions[1].geomAbsoluteEpsilon*1000
    outfile.write('GEOM_ABSOLUTE_EPSILON\tGeometric absolute epsilon\tmm\t'+str(gae)+'*ul\n',is_bold=0,cell_colors=["GREEN"])

    # add internal formula    [userFormulalistName,internalFormulaListName]=createListofUsedParameters()
    [userFormulaListName,internalFormulaListName]=createListofUsedParameters()
    #print 'in Internal Formulas :  internalFormulaListName',internalFormulaListName
    listAllParametersALL=reOrderListofParameters(userFormulaListName+internalFormulaListName)
    #print 'in Internal Formulas :    list of parameters with formula',listAllParametersALL

    listInternalFormulaNames=[]
    for iter in listAllParametersALL:
        listInternalFormulaNames.append(iter.name.split()[0])
    for iter in userFormulaListName:
       listInternalFormulaNames.remove(iter)
    #print 'in Internal Formulas :    list of parameters with formula',listInternalFormulaNames
    listAllParameters=[]
    for iter in listInternalFormulaNames:
       listAllParameters.append(ParameterGeom[iter])

    #write one line for each parameter
    for param_i in listAllParameters:
       debugPrint(param_i.name.split())

       # manage unit (if degree or without unity))
       if len(param_i.name.split())>1 :
          A=param_i.name.split()[2]
       else:
          A=' '
       debugPrint(str(A))   
       if ('degree' or 'Degree') in A:
          # Case of degree  
          formula=manageAngle(param_i.expression)
          outfile.write(param_i.name.split()[0]+'\t \tdeg\t'+formula+'\n',is_bold=0,cell_colors=["GREEN","GREEN","GREEN","GREEN"])
          
       else:
          if '1' == A:
             # case of no unit (not mm nor deg unit)
             outfile.write(param_i.name.split()[0]+'\t \t1\t'+param_i.expression+'\n',is_bold=0,cell_colors=["GREEN","GREEN","GREEN","GREEN"])
          else:
             # case of mm
             formula=manageUnitmm(param_i.expression)
             outfile.write(param_i.name.split()[0]+'\t \tmm\t'+formula+'\n',is_bold=0,cell_colors=["GREEN","GREEN","GREEN","GREEN"])



    # PL add point formula
    outfile.write('EPS\tGeometric local epsilon\tmm\t'+str(10000*eps)+'*ul\n',is_bold=0,cell_colors=["GREEN"])
    outfile.write('EPSA\tGeometric angular local epsilon\tdeg\t'+str(eps*100000)+'*uv\n',is_bold=0,cell_colors=["GREEN"])
    digits=len(str(len(flux_point_coordinates)))
    i=1
    #print flux_point_coordinates
    for coords in flux_point_coordinates:
       #print P
       if coords[3] == 1:
          # write the point
          if "Cartesian" in coords[4]:
             #case of cartesian coordinate
             outfile.write('PX'+str(i).zfill(digits)+'\tX Point '+str(i).zfill(digits)+'\tmm\t'+coords[5]+'\n',is_bold=0,cell_colors=["GREEN"])
             outfile.write('PY'+str(i).zfill(digits)+'\tY Point '+str(i).zfill(digits)+'\tmm\t'+coords[6]+'\n',is_bold=0,cell_colors=["GREEN"])
          else:
             #case of Polar coordinate system
             angleVar=manageAngle(coords[6])
             #print angleVar
             outfile.write('PX'+str(i).zfill(digits)+'\tRadius Point '+str(i).zfill(digits)+'\tmm\t('+coords[5]+')*Cos('+str(angleVar)+')'+'\n',is_bold=0,cell_colors=["GREEN"])
             outfile.write('PY'+str(i).zfill(digits)+'\tAngle Point '+str(i).zfill(digits)+'\tmm\t('+coords[5]+')*Sin('+str(angleVar)+')'+'\n',is_bold=0,cell_colors=["GREEN"])
       i=i+1

def manageAngle(angleString):
   # add uv in parameter for angle
   #print "\nin manageAngle   angleString ", angleString

   # extract float from characters and send back float numbers
   result=re.findall(r"[-+]?\d*\.\d+|\d+",angleString)
   res = []
   [res.append(x) for x in result if x not in res]

   if len(res) == 0:
      s=angleString
   else:
       variable=''
       s=angleString
       # for each number do the procedure (add *uv)
       i=0
       for var in res:
          i = 0
          #print "s ",s,"  var ",var," res ",res
          A=s.split(var)
          #print A
          #print A[1][:3]
          #print A[1][0]
          for k in range(len(A)-1): 
               #print "  k ",k, "1 ",variable,"2 ", A, A[k],"mid", A[k+1], var
               if len(A[k])>2 and A[k][:3]=='*uv':
                     variable = A[k]+var+A[k+1]
                     i = i + 1
                     s=variable
               else:
                  # check particular case of **, E- or E+
                  if len(A[k])>1 and (A[k][-2:]=='**' or A[k][-2:]=='E-'  or A[k][-2:]=='E+'):
                     # do nothing this is an exponant or exponential value (1.5E-5 for instance)
                     #print "do nothing", variable, var, i, A, k, len(A)
                     if i==0:
                        i+=1
                        variable = A[k]
                     variable += var
                     variable += A[k+1]
                     s=variable
                  else :
                     # add *ul only if the number is before and after an operator
                     if A[k+1]=='' :
                        #print "in ''", variable,var, A[k][-1:]
                        if i==0:
                           i+=1
                           variable = A[k]
                        variable += var
                        # check if ul already in previous part with *  or /
                        #print "check if already uv ",s[-3:]
                        if A[k][:-1] in ' */':
                           if 'ul' not in s[-3:]: 
                              variable += '*uv'
                        else:
                           # add ul if + or - is precedent sign
                           if  ((A[k][-1:] in '+-')  and (len(A[k][:-1])>=0))  or (float(var) < 0):
                              variable += '*uv'
                        s=variable
                     else:
                        if A[k+1][0] in '+-)' and (A[k][-1:] in '+-' or (float(var)) < 0):
                           if len(A[k+1])>1:
                              # check if power function (if only enough character)
                              if A[k+1][1] in '*' and A[k+1][0] in '*':
                                 #print "in power function"
                                 # do nothing for power function
                                 if i==0:
                                    i+=1
                                    variable = A[k]
                                 variable += var
                                 variable += A[k+1]
                                 s=variable
                              else:
                                 if i==0:
                                    i+=1
                                    variable = A[k]
                                 variable += var
                                 variable += '*uv'
                                 variable += A[k+1]
                                 s=variable
                           else:
                              #print "in +-*/", variable, var
                              if i==0:
                                i+=1
                                variable = A[k]
                              variable += var
                              # avoid 0.0 becoming 0*uv.0
                              if A[k+1][0]<>'.':
                                 variable += '*uv'
                              variable += A[k+1]
                              s=variable
                        else:
                           #Check if sine function in previous
                           list=['Sind','Cosd','sind','cosd']
                           m=0
                           B=A[k]
                           for j in list:
                             if j in B:
                                m=m+1
                           #print "m ",m,B
                           if m>0:
                              #case of function in degrees => add *uv
                              #print "case of sine function, set degrees *uv"
                              if i==0:
                                 i+=1
                                 variable = A[k]
                              variable += var
                              # add uv if + or - is precedent sign
                              if (A[k][-1:] in '+-(') or (float(var) < 0):
                                 # remove case of 0.0 which becomes 0*uv.0
                                 if checkInFunctionorNot(A[k]):
                                    if A[k+1][0]<>'.':
                                       variable += '*uv'
                                 else:
                                    if A[k+1][0]<>'.':
                                       variable += '*uv'
                              variable += A[k+1]
                              s=variable
                           else :
                              #print "last case do nothing"
                              if i==0:
                                 i+=1
                                 variable = A[k]
                              variable += var
                              # add uv if 180 or 360 or next value='.'
                              #if var in ['180','360'] :
                              #   variable += '*uv'
                              #print "k ",k,  "len(A)",len(A)
                              if A[k+1]=='.' and k==len(A)-2:
                                 # specific case of last value
                                 variable+=".*uv"
                              else:
                                 variable += A[k+1]
                              s=variable

   #print s,"end of manageAngle"
   return s

def manageUnitmm(angleString):
   # add ul in parameter for mm
   #print "*********************        in manageUnitmm   angleString ", angleString
   noAddLastValue=0
   
   # extract float from characters and send back float numbers
   result=re.findall(r"[-+]?\d*\.\d+|\d+",angleString)
   res = []
   [res.append(x) for x in result if x not in res]

   if len(res) == 0:
      s=angleString
   else:
       s=angleString
       # for each number do the procedure (add *ul)
       for var in res:
          variable=''
          i = 0
          #print "s ",s,var,res
          A=s.split(var)
          #print A
          #print len(A)
          #print A[1][:3]
          #print A[1][0]
          for k in range(len(A)-1): 
               variable=variable+A[k]+var
               #print "  k ",k, "1 ",variable,"2 ", A, A[k],"mid", A[k+1], var
               if len(A[k])>2 and A[k][:3]=='*ul':
                  #print "Case 0"
                  if A[k+1][:3]=='*ul':
                     #variable = variable+A[k+1]
                     i = i + 1
                     s=variable
               else:
                  # check particular case of **
                  if len(A[k])>1 and (A[k][-2:]=='**' or A[k][-2:]=='E-'  or A[k][-2:]=='E+'):
                     # do nothing this is an exponant
                     #print "** or E- or E+  => do nothing", variable, var, i, A, k, len(A)
                     #variable += A[k+1]
                     s=variable
                  else :
                     # add *ul only if the number is before and after an operator
                     if A[k+1]=='' :
                        #print "in ''", variable,var, A[k][-1:]
                        # check if ul already in previous part with *  or /
                        #print "check if already ul ",s[-3:]
                        if (A[k][-1:] in ' *') and len(A[k][-1:])>=0 :
                           #print "case */", A[k][:-1],"  1 do nothing"
                           print " "
                           #if 'ul' not in s[-3:] and A[k]<>'': 
                           #if 'ul' not in s[-3:] : 
                           #   variable += '*ul'
                        else:
                           # add ul if + or - is precedent sign
                           if   ((A[k][-1:] in '+-')and (len(A[k][:-1])>0))  or (float(var) < 0):
                              #print "previous sign -+"
                              variable += '*ul'
                           else:
                              #print "in else part"
                              # case of only one value, or var is starting by sign +
                              if len(A[k])==0 or var[0]=='+':
                                 # add '*ul' (positive number alone)
                                 variable += '*ul'
                        s=variable
                     else:
                        #print "A[k+1] ",A[k+1], "   A[k+1][0] ", A[k+1][0] ," A[k] ",A[k]," A[k][-1:] ",A[k][-1:]
                        if A[k+1][0] in '+-)' and (A[k][-1:] in '+-' or (float(var)) < 0):
                           if len(A[k+1])>1:
                              # check if power function (if only enough character)
                              if A[k+1][1] in '*' and A[k+1][0] in '*':
                                 #print "in power function"
                                 # do nothing for power function
                                 #variable += A[k+1]
                                 s=variable
                              else:
                                 #print "add ul 2 ",
                                 if len(A[k])<>0 or k==0:
                                    variable += '*ul'
                                 #variable += A[k+1]
                                 s=variable
                           else:
                              #print "in +-*/", variable, var
                              # avoid 0.0 becoming 0*ul.0
                              if A[k+1][0]<>'.':
                                 variable += '*ul'
                              #variable += A[k+1]
                              s=variable
                        else:
                           #Check if sine function in previous
                           list=['Sind','Cosd','sind','cosd']
                           m=0
                           B=A[k]
                           for j in list:
                             if j in B:
                                m=m+1
                           #print "m ",m,B
                           if m>0:
                              #case of function in degrees => add *uv
                              #print "case of sine function manageUnit, set degrees *uv"
                              #print "A[k][-1:]",A[k][-1:],"  var ",var
                              # add uv or ul if + or - is precedent sign
                              if (A[k][-1:] in '+-(') or (float(var) < 0) or var[0]=='+':
                                 #print "boolean ",checkInFunctionorNot(A[k]),"  ",A[k],"other ",A[k+1][0:3]
                                 # remove case of 0.0 which becomes 0*uv.0 and avoid 180 becoming 1*uv*80
                                 if checkInFunctionorNot(A[k]) :
                                    if A[k+1][0]<>'.' and isFloat(A[k+1][0])==False:
                                       #print " Case next character is point or character"
                                       if len(A[k+1])>2:
                                          #print " Case len(A[k+1])>2 "
                                          if A[k+1][0:3]<>"*uv" :
                                             #print " Case different uv"
                                             variable += '*uv'
                                       else:
                                          #print " case shorter"
                                          variable += '*uv'
                                 else:
                                    if A[k+1][0]<>'.':
                                       # do not add it if it is already in A[k+1]
                                       variable += '*ul'
                                    else:
                                       if A[k+1]=='.' and k==len(A)-2:
                                          # specific case of last value
                                          variable+=".*uv"
                                          noAddLastValue=1
                              #variable += A[k+1]
                              s=variable
                           else :
                              #print "last case do nothing ",i,k, var
                              #variable += A[k+1]
                              if (A[k+1]=='.' and k==len(A)-2) :
                                 # specific case of last value
                                 variable+=".*uv"
                                 noAddLastValue=1
                              else:
                                 if A[k+1][0]==')' and (A[k][-1:] =='('):
                                    #print  "          except specific case of ) "
                                    variable+="*ul"
                              s=variable
                              #print "   s in last case do nothing ",s,k
          if noAddLastValue:
             # do not add last value (which should be a point)
             pass
          else:
             variable += A[len(A)-1] 
          s=variable  
          #print "end of iteration s",s     
   #print " ********    ",s, "  end of manageUnit"
   return s

def checkInFunctionorNot(A):
   # Check if function sin,cos, if we are stil in the function
   # principle : count the number of parenthesis ( or ) and then deduce if still in function
   # return a boolean true if in fonction
   list=['Sind','Cosd','sind','cosd','SIND','COSD']
   res=[]
   for fct in list:
      # count the starting index of last occurence in the string
      n=A.rfind(fct)
      # reduce the string to analyze to the last part
      B=A[n:]
      # count the number of input parenthesis
      nParenthesisIn  = B.count("(")
      # count the number of output parenthesis
      nParenthesisOut = B.count(")")
      if nParenthesisIn> nParenthesisOut:
         #Check that at least one out parenthesis has been defined
         if nParenthesisOut>0:
            result=False
         else:
            result=True
      else:
         result=False
      res.append([n,result])

   # check the last one
   i=0
   imax=0
   index=-1
   for result in res:
      n=result[0]
      if n >imax:
         imax=n
         index=i
      i=i+1
   return res[index][1]



def isFloat(num):
   try:
      float(num)
      return True
   except:
      return False

   
    #PL



#     # Point coordinates
#     nb = len(flux_point_coordinates)
#     for coords in flux_point_coordinates:
#         n,x,y = coords[0],coords[1],coords[2]
#         writePtCoords(outfile,n,x,y)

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

#######################################################################
# Check if center point are already existing and take their definition in case they are parameterized
# input x,y coordinates of points + digits
# output x,y, points or formula

def checkExistingCenterPoint(x,y,digits,flux_point_coordinates):
   # loop on existing points
   i=1
   for coords in flux_point_coordinates:
      X= coords[1]
      Y= coords[2]
      n = coords[0] # id
      visib = coords[3]
      #print "in checkExistingCenterPoint ",x,y,"  ",X,Y,"  " 
      if visib ==1 :
         if (abs(float(x)-float(X))<eps) and (abs(float(y)-float(Y))<eps) :
            #this point is existing
            x='PX'+str(i).zfill(digits)
            y='PY'+str(i).zfill(digits)
            #print "_visib_1___________ j",i,x,y,X,Y
            return [x,y]
      else:
         # case of non visible point (example center point out of the sector)
         x=coords[5]
         y=coords[6]
         #print "_visib_0____________ j",i,x,y,X,Y
         return [x,y]

      i=i+1
   return [x,y]


########################################################################
# Write xls file "Point" section
def writeAllPoints(outfile,flux_point_coordinates):
    debugPrint("\n*** Start writeAllPoints : \n "+str(flux_point_coordinates).replace('[','').replace('],','\n').replace(']]','\n'))
    # Header
    outfile.write('\nPoint\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    # PL outfile.write('\nPoint\tCoordinate type\tPolar\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tComment\tUnit\tExpression\tProperty\n',is_bold=1,cell_colors=["ORANGE"])
    # Points
    nb = len(flux_point_coordinates)
    debugPrint("nb "+str(nb))
    #print flux_point_coordinates
    digits=len(str(len(flux_point_coordinates)))
    i=1
    #print "in writeAllPoints   flux_point_coordinates ",flux_point_coordinates
    for coords in flux_point_coordinates:
        #print "in writeAllPoints ",i
        debugPrint(str(coords[0]))
        n = coords[0] # id
        visib = coords[3] # 1:Visible, 0:Invisible, -1:No exist
        debugPrint("visib "+str(visib))
        if visib ==1 :
           debugPrint("OK ")
           x='PX'+str(i).zfill(digits)
           y='PY'+str(i).zfill(digits)
        else:
           # take coordinates from formula part
           x,y = coords[5],coords[6] # x,y
           #print "in writeAllPoints invisible Center point i X Y ",i,x,y
           # Check if point already existing for center of arc of circle
           #[x,y] = checkExistingCenterPoint(X,Y,digits,flux_point_coordinates)
        writePoints(outfile,n,x,y,visib)
        i=i+1
    #PL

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
#        for each face call : writeFaceLocation(outfile,x,y,reg,label)
# Param: region_dict : {"Magnet" : [FaceAutomatic[1],FaceAutomatic[3]...], ...}
#        face_location: dict { f1 : [x1,y1,region1], f2 : [x2,y2,region2]  ... }  eg: {'5' : [22.2,11.5,'Magnet'], '3' : [5.0,23.0,'Yoke'], ...}
#        faces_mag: list of magnet faces, eg: [FaceAutomatic[6], FaceAutomatic[5], FaceAutomatic[3]]
#        lines_mag: [linexp1,...] one line for each magnet
#        coordsys_names: coord.sys names for each line in 'lines_mag' (same element number, same order in the three last lists)
def writeAllFaceLocations(outfile,region_dict,face_location,faces_mag=None,lines_mag=None,coordsys_names=None):
    # Header
    outfile.write('\nFace location\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tComment\tUnit\tExpression\tNature\tExploitation line\tLocal coor. system\tPolarisation mode\tRef. coord. system\tAngle vs x-axis\n',
                  is_bold=1,cell_colors=["ORANGE"])

    # write >>>>>
    # 1) Yoke and Magnet faces
    debugPrint("\n*** writeAllFaceLocations\n\tregion_dict.keys() = "+str(region_dict.keys())+"\n\tface_location = "+str(face_location))
    faces_done = []
#     for reg in region_dict.keys():
    for reg in ['Yoke','Magnet']:
        face_counter = 0
        if reg=="Magnet":
            face_list = faces_mag
        else:
            face_list = region_dict[reg]

        for face in face_list:  # "Hole" / "Magnet" ...
            faces_done.append(str(face))
            face_counter += 1
            str_face  = str(face) # '5'   (for FaceAutomatic[5])
            x         = face_location[str_face][0]
            y         = face_location[str_face][1]
            typeCoord = face_location[str_face][2] # 1 for cartesian type coordinate  2 for polar
            label = reg+'_'+str(face_counter)

            if reg=="Magnet":
                expl_line = lines_mag[face_counter-1]
                cs_name = coordsys_names[face_counter-1]
                writeFaceLocation(outfile,x,y,typeCoord,reg,label,expl_line,cs_name)
            else:
                writeFaceLocation(outfile,x,y,typeCoord,reg,label)

    debugPrint("\nfaces_done = "+str(faces_done))
    # 2) all the other faces (other than Yoke and Magnet)  => Hole
    face_counter = 0
    reg = "Hole"
    for face in face_location.keys():
        if not face in faces_done:
            face_counter += 1
            label = reg + "_"+str(face_counter)
            x         = face_location[face][0]
            y         = face_location[face][1]
            typeCoord = face_location[face][2] # 1 for cartesian type coordinate  2 for polar
            #print "In writeAllFaceLocation ",x,y,typeCoord
            writeFaceLocation(outfile,x,y,typeCoord,reg,label)


########################################################################
# Write xls file "Interface gap" and "Dimension" section
def writeInterfaceGapAndDim(outfile):
    outfile.write('\nInterface gap\n',is_bold=1,cell_colors=["YELLOW"])
    outfile.write('Label\tComment\tUnit\tExpression\tLine support\n\n',is_bold=1,cell_colors=["ORANGE"])

    outfile.write('\nDimension\tCoordinate type\tCartesian\n',is_bold=1,cell_colors=["YELLOW","ORANGE","GREEN"])
    outfile.write('Label\tType\tEnd type\tStart point\tEnd point\tCenter point\tRadius (length)\tAnchor point 1st coor.\tAnchor point 2nd coor.\n',
                  is_bold=1,cell_colors=["ORANGE"])


def is_number_tryexcept(s):
    # Returns True is string is a number.
    try:
        float(s)
        return True
    except ValueError:
        return False

#########################################################
# Coupe un text en deux au ':'   ex: "s1:s2"  =>  [s1,s2]
#        ex: "s1" => [s1,""]    ex:  ":s2" => ["",s2]
# params: s: le String à traiter
# retourne: [s1,s2]  où s1 et s2 peuvent être ""
#########################################################
def cutStringAtTwoPoints(s):
    limit = s.find(':')
    if limit>0:
        s1 = s[0:limit].strip()
        if limit==len(s)-1:
            s2 = ""
        else:
            s2 = s[limit+1:].strip()
        return [s1,s2]
    else:
        return [s.strip(),""]  
        
def getName(s):
    return cutStringAtTwoPoints(s)[0]


def isCharacterInParameterFormula(char_list,test_list):
# char_list and test_list are list of characters
# return the components in test_list which includes all components of char_list

    # initializing K
    K = 1

    # using a for loop and a set to filter strings
    res = []
    number=[]
    for ele in formula:
        count = 0
        for ch in char_list:
            count += ele.count(ch)
            if count >= K:
                res.append(ele)
                break
        number.append(count)
    return [res,number]

############################################################
# re-order the list of parameters so that they can be created in the right order
# input  : list of name of parameters to consider
# output : new list of parameters
############################################################
def reOrderListofParameters(listParametersName):

      #print "in reOrderListofParameters  ",listParametersName
      # Create list of parameters to analyze
      listParameters=[]
      for name in listParametersName:
          listParameters.append(ParameterGeom[name])
      #print "listParameters", listParameters
      finishParameter = []
      onGoingParameter = []
      # Create the list of Geometrics Parameters
      # finishParameter : the parameter we can create (without dependancy)
      # onGoingParameter : the parameter we have to check the dependancies
      for vp in listParameters:
         try :
            toto = float(vp.expression)
            vpName = getName(vp.name)
            finishParameter.append(vpName)
         except :
            vpName = getName(vp.name)
            onGoingParameter.append(vpName)

      # Log(),Log10(),Exp(),Sqrt(),^2,^,Abs(),Min(,),Valid(,,)
      # Sign(),Max(,),Trapez(,,,),Modulo(,),Int()
      # ValidLR(,,,1,1),ValidLR(,,,0,1),ValidLR(,,,1,0),ValidLR(,,,0,0)
      # Cos(),Sin(),Tan(),Cosd(),Sind(),Tand(),Cosh(),Sinh(),Tanh()
      # Acos(),Asin(),Atan2(,),Acosd(),Asind(),Atan2d(,),Acosh(),Asinh(),Atanh()
      # Pi(),Mu0(),Nu0(),Eps0()
      listOperateur = ["Log","Log10","Exp","Sqrt","^2","^","Abs","Min","Valid","Sign","Max","Trapez","Modulo","Int","ValidLR", \
                       "Cosd","Sind","Tand","Cosh","Sinh","Tanh","Cos","Sin","Tan", \
                       "Acosd","Asind","Atan2d","Acosh","Asinh","Atanh","Acos","Asin","Atan2", \
                       "Pi","Mu0","Nu0","Eps0"]
      maxIter = len(onGoingParameter)
      for iter in range(maxIter) :
         if len(onGoingParameter) > 0 : 
            for i in onGoingParameter :
               formula = ParameterGeom[i].expression
               for op in listOperateur : 
                  formula = formula.replace(op,"")
               formula = formula.replace("/","+")
               res = re.split("[-,()**+]", formula)
               notCorrect = False
               for j in res : 
                  if not is_number_tryexcept(j) and j not in  finishParameter and j <> '' :
                     notCorrect = True
               if not notCorrect : 
                  finishParameter.append(i)
                  del onGoingParameter[onGoingParameter.index(i)]

         #Check particular case of xxxE-6*dummy
         if len(onGoingParameter) > 0 :
            for i in onGoingParameter :
               formula = ParameterGeom[i].expression
               for op in listOperateur : 
                  formula = formula.replace(op,"")
               formula = formula.replace("/","+")
               #remove - from list of variables to take
               res = re.split("[,()**+]", formula)
               notCorrect = False
               for j in res : 
                  if not is_number_tryexcept(j) and j not in  finishParameter and j <> '' :
                     notCorrect = True
               if not notCorrect : 
                  finishParameter.append(i)
                  del onGoingParameter[onGoingParameter.index(i)]
      #print 'in reorder ',finishParameter
      finalList=[]
      #Add the geometrics parameters in py file
      for vp in finishParameter:
          finalList.append(ParameterGeom[vp])

      return finalList


#################################################################
# Create a list of parameters used by points formula
# input : list of existing points
# output : list of used parameters with float or with formula
#################################################################
def createListofUsedParameters():
    listAllParameters=[]
    finishlistofParameters=[]
    listAllParametersName=[]
    finishlistofParametersName=[]
    listAllFormulaPoints=[]
    # create list of parameters
    for vp in ParameterGeom[ALL]:
        listAllParameters.append(vp)
        listAllParametersName.append(vp.name.split()[0])
    # create list of all formula points
    for pointXY in Point[ALL]:
        try:
            listAllFormulaPoints.append(pointXY.uvw[0])
            listAllFormulaPoints.append(pointXY.uvw[1])
        except:
            # in case of PointCoordinateR08
            listAllFormulaPoints.append(str(pointXY.uvwR08[0]))
            listAllFormulaPoints.append(str(pointXY.uvwR08[1]))
    # add parameters linked to polar coordinate (angleZ part)
    listPolarCoordSys=[]
    for pointXY in Point[ALL]:
       A=pointXY.coordSys.type()
       if "Cart" not in A:
          if pointXY.coordSys not in listPolarCoordSys:
             listPolarCoordSys.append(pointXY.coordSys)
    #print "listPolarCoordSys ", listPolarCoordSys
    for coordSys_i in listPolarCoordSys:
       #print " polar cood name ",coordSys_i.name
       listAllFormulaPoints.append(coordSys_i.rotationAngles.angleZ)

    # Log(),Log10(),Exp(),Sqrt(),^2,^,Abs(),Min(,),Valid(,,)
    # Sign(),Max(,),Trapez(,,,),Modulo(,),Int()
    # ValidLR(,,,1,1),ValidLR(,,,0,1),ValidLR(,,,1,0),ValidLR(,,,0,0)
    # Cos(),Sin(),Tan(),Cosd(),Sind(),Tand(),Cosh(),Sinh(),Tanh()
    # Acos(),Asin(),Atan2(,),Acosd(),Asind(),Atan2d(,),Acosh(),Asinh(),Atanh()
    # Pi(),Mu0(),Nu0(),Eps0()
    listOperateur = ["Log","Log10","Exp","Sqrt","^2","^","Abs","Min","Valid","Sign","Max","Trapez","Modulo","Int","ValidLR", \
                     "Cosd","Sind","Tand","Cosh","Sinh","Tanh","Cos","Sin","Tan", \
                     "Acosd","Asind","Atan2d","Acosh","Asinh","Atanh","Acos","Asin","Atan2", \
                     "Pi","Mu0","Nu0","Eps0"]
    maxIter = len(listAllFormulaPoints)
    workingListofParametersName=[]
    workingListofParametersName=listAllParametersName
    for iter in range(maxIter) :
        formula = listAllFormulaPoints[iter]
        for op in listOperateur : 
            formula = formula.replace(op,"")
        formula = formula.replace("/","+")
        res = re.split("[-,()**+]", formula)
        for j in res : 
           if not is_number_tryexcept(j) and j not in  finishlistofParametersName and j <> '' :
              # if xxxE-6, it remains xxxE which is not an existing formula
              if j in workingListofParametersName :
                 finishlistofParametersName.append(j)
                 workingListofParametersName.remove(j)

    #print '1st list of used parameters ',finishlistofParametersName
    #print '1st list of non used parameters ',workingListofParametersName


    # redo list to find out dependancies
    for i in range(15):
        maxIter=len(finishlistofParametersName)
        count=0
        for iter in range(maxIter) :
            formula = ParameterGeom[finishlistofParametersName[iter]].expression
            for op in listOperateur : 
                formula = formula.replace(op,"")
            formula = formula.replace("/","+")
            res = re.split("[-,()**+]", formula)
            for j in res : 
               if not is_number_tryexcept(j) and j not in  finishlistofParametersName and j <> '' :
                  # if xxxE-6, it remains xxxE which is not an existing formula
                  if j in workingListofParametersName :
                     finishlistofParametersName.append(j)
                     workingListofParametersName.remove(j)
                     count=count+1
        if count == 0 :
            # stop the process
            break

    #print 'list of used parameters ',finishlistofParametersName
    #print 'list of non used parameters ',workingListofParametersName
    
    # separate parameters in simple values (user parameter)and with formula (internal formula
    userParameterName=[]
    formulaParameterName=[]
    maxIter=len(finishlistofParametersName)
    for iter in range(maxIter):
       if isFloat(ParameterGeom[finishlistofParametersName[iter]].expression):
          # this is a float
          userParameterName.append(finishlistofParametersName[iter])
       else:
          # this is with a formula
          formulaParameterName.append(finishlistofParametersName[iter])
    

    return [userParameterName,formulaParameterName]



########################################################################
########################################################################
# The following parameters have been deleted from macro input,
#    and default values used for: magnet=True, inner=True
# .  magnet           Boolean  1  1    True      Magnet = Yes / Slot = No
# .  inner            Boolean  1  1    True      Inner sector = Yes / Outer = No


"""
CreateFluxMotorInnerMagnet : creates a FluxMotor part from a Flux project

@param  res_file_name    File     1  1    None      Result Excel file
@param  is_symmetric     Boolean  1  1    True      Symmetrical part?
@param  faces_yoke       Face     1  ?    None      Yoke faces
@param  faces_mag        Face     1  ?    None      Magnet faces
@param  lines_mag        Line     1  ?    None      Line to display polarization per magnet
@param  cs_mag           CoordSys 1  ?    None      CoordSys to orient polarization per magnet
@param  is_conseq        Boolean  1  1    False     Consequent poles?
"""

def CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name,is_symmetric,faces_yoke,faces_mag,lines_mag,cs_mag,is_conseq=0):
#
    #==============================================
    # In this macro we treat only outer magnets with not-consequant poles
    inner_or_outer = "INNER" #if outer else "INNER"
    part_type = "MAGNET" #if magnet else "SLOT"
#     is_conseq = 0
    #==============================================

    # Region dictionnaire (to class input regions)
    region_dict = {"Magnet" : faces_mag,
                   "Yoke"   : faces_yoke} # eg: faces_yoke=[FaceAutomatic[1],FaceAutomatic[3]...]


    debugPrint("Magnet faces : "+str(faces_mag))
    debugPrint("Mag lines : "+str(lines_mag))
    debugPrint("Coord.sys : "+str(cs_mag))


    # 1) Checks:
    #============
    if len(LigneCurve[ALL]):
        raise UserException(dict_msg[50])

    checkMacroParameters(faces_yoke,faces_mag,lines_mag,cs_mag)

    # 2) Create result file; accepted extinsions: .txt and .xls  (extinsion par default = '.xls')
    #=======================
    res_file_name = checkFileExt(res_file_name)

    # if existing file => exception (except of setting: overwrite_xls_file = True)
    checkExistingResultFile(res_file_name)
    debugPrint("\nResult file: "+res_file_name)
    outfile = createResultFile(res_file_name)

    try:

        # 3) Fill internal tables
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

        # The line between PS1 and PS4 must be only one invisible arc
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

        # The magnet edges are allways visible, except at the axis of the symmetry (if sym component)
        #   At the 'teta border' the magnet edges are visible (lines separating 2 poles N/S), but the other
        #   border lines are invisible, that is why we must distinguish magnet lines.
        visib_mag_lines = getVisibleMagnetLineIds(region_dict,is_symmetric)  # =>  e.g: ['8', '1170', '1130', '1335', '22', ...]

        # Set the line visibilities (according to inner/outer position)
        # (for the points: only PS1&PS4/inner sector or PS2&PS3/outer sector are invisible  => writeSectorPoints)
        r_invisible = getInvisibleRadius(inner_or_outer,id,od)
        flux_line_segment_points = setLineVisibilities(flux_point_coordinates,flux_line_segment_points,r_invisible,teta,visib_mag_lines)
        flux_line_arc_points = setLineVisibilities(flux_point_coordinates,flux_line_arc_points,r_invisible,teta,visib_mag_lines,inner_or_outer)
        # Adjust point visibilities (on border segments): point connected to invisible lines => set point invisible (except of PSn)
        flux_point_coordinates = adjustPointVisibilities(flux_point_coordinates,flux_line_segment_points,flux_line_arc_points)

        # To allow more flexibility at the sector borders (put more or less part then the calculated "SN" in the motor, or modify ID,OD,
        # detect the border points, and replace the numerical values by parametrized formulas.
        # eg: we want to have in the xls file     X10	117.309442213     => replaced by   123.35*ul*Cosd(VE)
        #                                         Y10	38.116148329      => replaced by   123.35*ul*Sind(VE)
        flux_point_coordinates = parametrizeSectorBorderPoints(flux_point_coordinates,id,od,sn,teta)


        # 4) Write xls file
        #====================
        writeHeaderFamily(outfile,part_type,inner_or_outer,is_symmetric,is_conseq)
        writeHeaderUnitManager(outfile)
        writeHeaderReferenceStructuralData(outfile,part_type,od,id,sn,is_conseq)

        writeAllInternalFormulas(outfile,flux_point_coordinates,is_symmetric,is_conseq) # "Internal formula" block
        writeOutputFormulas(outfile,part_type)
        writeSectorPoints(outfile,inner_or_outer)
        writeAllPoints(outfile,flux_point_coordinates) # "Point" block
        writeAllLines(outfile,flux_line_segment_points,flux_line_arc_points) # "Line" block
        coordsys_names = writeCoordSys(outfile,cs_mag) # "Polarization coor. system" block for Magnets
        writeAllFaceLocations(outfile,region_dict,face_location,faces_mag,lines_mag,coordsys_names) # "Face location" block
        writeInterfaceGapAndDim(outfile) # "Interface gap" block

        used_coord_sys_names = [] # clean global variable

        print "\n*********************************************************"
        print "*  The result is in the "+res_file_name+" file "
        print "*  Sector parameters: Outer diameter = "+str(od)
        print "*                     Inner diameter = "+str(id)
        print "*                     No. poles      = "+str(sn)
        print "*********************************************************\n"

        # Print warning if not all the faces have been identified (there are too small faces in the geometry)
        # The xls file is created, but in the "Face location" block the is at least one missing assignment.
        checkIdentifiedFaces(face_location)

    except:
        raise
    finally:
        if outfile:
            outfile.close()


