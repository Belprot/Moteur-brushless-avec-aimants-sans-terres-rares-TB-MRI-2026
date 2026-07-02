#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/MSAP_v1.0_A_THICKER_MOT_DEFLUX_A.FLU')

saveProjectAs('../mot_spoke/mot_spoke_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

Scenario['ONDULATION_COUPLE_IREF_32_5DEG','PERIODE_ET_DEMI'].delete()
deleteMesh()

FaceAutomatic[73].delete()
FaceAutomatic[84].delete()
FaceAutomatic[74].delete()
FaceAutomatic[75,76,77,78,80,81,79,8].delete()
FaceAutomatic[71,72,65,66,67,68,69,70,82,64].delete()
FaceAutomatic[92].delete()
LinePropagated[331].delete()
LinePropagated[336].delete()
Line[341,346,351,364,356,368,331,336,326,284,282,281,371,323,324,369,328,327,333,338,330,334,343,348,353,340,337,344,361,347,366,350].delete()
Line[279,371,369,374,377,372,380,375,378,383,381,386,384,389,387,392,390,395,393,280].delete()
Line[379,382,332,329,376,325,373,322,370,285,283,349,394,345,391,388,342,339,385,335].delete()
FaceAutomatic[83].delete()
Line[370,283,285,349,394,345,391,388,342].delete()
Line[370,283,285].setVisible()

Line[ALL].setVisible()

LinePropagated[339].delete()
Line[382,385,335,379,329,332,376,373,325,370,322,285,283].delete()
saveProject()

saveProject()

PointPropagated[272,270,304,299,273,301,306,274,277,276,305,308,281,278,280,310,307,282,285,284,288,286,289,309,312,292,290,293,311,314,313,294,264,296,261,263,265,298,295,266,269,300,297,268].delete()
saveProject()

PointCoordinates[245].delete()
PointCoordinates[246].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[244],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[248]],
            nature=Nature['STANDARD'])

Point[247].uvw=['ROTOR_DIA/2',
                'MAGNET_ANGLE/2',
                '0']


Point[247].uvw=['ROTOR_DIA/2',
                'BETA_DEG/2',
                '0']


Point[248].uvw=['ROTOR_DIA/2+MAGNET_THICK',
                '-BETA_DEG/2',
                '0']


Point[248].uvw=['ROTOR_DIA/2',
                '-BETA_DEG/2',
                '0']


FaceAutomatic[6].delete()
ParameterGeom['ROTOR_DIA'].expression='64'


LineArcPivotCoord[277,278].delete()
ParameterGeom['ROTOR_DIA'].expression='71'


ParameterGeom['ROTOR_CORE_LEN'].expression='20'


ParameterGeom['MAGNET_ANGLE'].delete()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].delete()
saveProject()

saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[244],
                            Point[241]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[241],
                            Point[244]],
                  nature=Nature['STANDARD'])

LineArcPivotCoord[277].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      'BETA_DEG/2-1'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='ROTOR_TIP_GAP',
              expression='2')

Point[243].uvw=['ROTOR_DIA/2',
                'ROTOR_TIP_GAP',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      '-ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='ROTOR_TIP_DEPTH',
              expression='2')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      '-ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      'ROTOR_TIP_GAP/2'],
                 nature=Nature['STANDARD'])

Point[261].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                'ROTOR_TIP_GAP',
                '0']


Point[261].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                'ROTOR_TIP_GAP/2',
                '0']


Point[243].uvw=['ROTOR_DIA/2',
                'ROTOR_TIP_GAP/2',
                '0']


saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[243],
                            Point[247]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[248],
                            Point[245]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[243]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[245]],
            nature=Nature['STANDARD'])

ParameterGeom['MAGNET_ANGLE'].delete()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].usedByWithName()
ParameterGeom['MAGNET_ANGLE'].delete()
Scenario['ONDULATION_COUPLE'].delete()
ParameterGeom['MAGNET_ANGLE'].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[246]],
            nature=Nature['STANDARD'])

saveProject()

PointCoordinates[246,261,243,245].color=Color['Pink_Dark']


saveProject()

lastInstance = ParameterGeom(name='MAGNET_LENTH',
              expression='10')

ParameterGeom['MAGNET_LENTH'].name='MAGNET_LENGTH'


ParameterGeom['MAGNET_THICK'].name='MAGNET_THICK_A'


lastInstance = ParameterGeom(name='MAGNET_THICK_B',
              expression='4')

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      'MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH',
                      '-MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

ParameterGeom['MAGNET_THICK_A'].expression='5'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                      '-MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                      'MAGNET_THICK_A/2'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[263]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[246]],
            nature=Nature['STANDARD'])

ParameterGeom['MAGNET_LENGTH'].expression='15'


ParameterGeom['MAGNET_THICK_A'].expression='8'


ParameterGeom['MAGNET_THICK_A'].expression='12'


Point[265].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                'MAGNET_THICK_B/2',
                '0']


Point[264].uvw=['ROTOR_DIA/2-ROTOR_TIP_DEPTH-MAGNET_LENGTH',
                '-MAGNET_THICK_B/2',
                '0']


saveProject()

PointCoordinates[262,263,264,265].color=Color['Pink_Dark']


saveProject()

ParameterGeom['MAGNET_THICK_A'].expression='15'


ParameterGeom['MAGNET_THICK_B'].expression='10'


saveProject()

saveProjectAs('../mot_spoke/mot_spoke_v1_construction_points.FLU')

saveProjectAs('../mot_spoke/mot_spoke_v1.FLU')

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+AIR_GAP_THICK/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+AIR_GAP_THICK/2',
                      '180'],
                 nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[266],
                            Point[267]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[267],
                            Point[266]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[245],
                            Point[243]],
                  nature=Nature['STANDARD'])

saveProject()

buildFaces()

PointCoordinates[265,264,263,262].mesh=MeshPoint['MAGNET']


Point[266].mesh=MeshPoint['AIR_GAP']


PointCoordinates[243,245,247,248].mesh=MeshPoint['AIR_GAP']


PointCoordinates[261,246].mesh=MeshPoint['MAGNET']


saveProject()

result = FaceAutomatic[7,65,64].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[68,67,66,7,74,73,72,71,70,69].region=RegionFace['ROTOR_IRON']


FaceAutomatic[87,86,95,85,84,64,92,91,90,89,88].region=RegionFace['MOBILE_AIR']


Face[96].region=RegionFace['MOBILE_AIR']


Face[96].color=Color['Turquoise']


Face[6].region=RegionFace['STATIC_AIR']


Face[6].color=Color['Turquoise']


Face[65].region=RegionFace['MAGNET_1']


Face[65].color=Color['Turquoise']


Face[83].region=RegionFace['MAGNET_2']


Face[83].color=Color['Turquoise']


buildFaces()

result = checkGeometry()

RegionFace['MAGNET_1'].color=Color['Blue_Dark']


RegionFace['MAGNET_1'].color=Color['Turquoise']


RegionFace['MAGNET_1'].color=Color['Magenta']


RegionFace['MAGNET_1'].color=Color['Yellow']


Face[82].region=RegionFace['MAGNET_3']


Face[82].color=Color['Turquoise']


Face[81].region=RegionFace['MAGNET_4']


Face[80].region=RegionFace['MAGNET_5']


Face[80].region=RegionFace['MAGNET_6']


Face[79].region=RegionFace['MAGNET_5']


Face[79].color=Color['Turquoise']


Face[80].region=RegionFace['MAGNET_5']


Face[80].color=Color['Magenta']


Face[78].region=RegionFace['MAGNET_6']


Face[78].color=Color['Turquoise']


Face[77].region=RegionFace['MAGNET_7']


Face[76].region=RegionFace['MAGNET_8']


Face[75].region=RegionFace['MAGNET_10']


Face[75].color=Color['Turquoise']


Face[76].region=RegionFace['MAGNET_9']


Face[77].region=RegionFace['MAGNET_8']


Face[78].region=RegionFace['MAGNET_7']


Face[78].color=Color['Turquoise']


Face[79].region=RegionFace['MAGNET_6']


RegionFace['MAGNET_3','MAGNET_5','MAGNET_7'].color=Color['Yellow']


RegionFace['MAGNET_10','MAGNET_2','MAGNET_6'].color=Color['Magenta']


saveProject()

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=true'])

viewGeometry['MAINVIEW'].setProperties(properties=['fullDevice=false'])

result = checkPhysic()

meshFaces()

displayArrowsOnMagnet()

deleteArrows()

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.44',
                                                                mur='1.354')

Material['N35H_MAGNET'].name='FB6N_MAGNET'

endMacroTransaction()

orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Direction',angle='180')
displayArrowsOnMagnet()

orientRegSurfMaterial(region=RegionFace['MAGNET_1'],coordSys=CoordSys['MAGNET_1'],orientation='Direction',angle='90')
displayArrowsOnMagnet()

orientRegSurfMaterial(region=RegionFace['MAGNET_3'],coordSys=CoordSys['MAGNET_3'],orientation='Direction',angle='90')
orientRegSurfMaterial(region=RegionFace['MAGNET_5'],coordSys=CoordSys['MAGNET_5'],orientation='Direction',angle='90')
orientRegSurfMaterial(region=RegionFace['MAGNET_7'],coordSys=CoordSys['MAGNET_7'],orientation='Direction',angle='90')
orientRegSurfMaterial(region=RegionFace['MAGNET_9'],coordSys=CoordSys['MAGNET_9'],orientation='Direction',angle='90')
displayArrowsOnMagnet()

saveProject()

orientRegSurfMaterial(region=RegionFace['MAGNET_10'],coordSys=CoordSys['MAGNET_10'],orientation='Direction',angle='270')
orientRegSurfMaterial(region=RegionFace['MAGNET_2'],coordSys=CoordSys['MAGNET_2'],orientation='Direction',angle='270')
orientRegSurfMaterial(region=RegionFace['MAGNET_4'],coordSys=CoordSys['MAGNET_4'],orientation='Direction',angle='270')
orientRegSurfMaterial(region=RegionFace['MAGNET_6'],coordSys=CoordSys['MAGNET_6'],orientation='Direction',angle='270')
orientRegSurfMaterial(region=RegionFace['MAGNET_8'],coordSys=CoordSys['MAGNET_8'],orientation='Direction',angle='270')
saveProject()

displayArrowsOnMagnet()

saveProject()

deleteMesh()

deleteArrows()

ParameterGeom['ROTOR_CORE_LEN'].expression='30'


ParameterGeom['ROTOR_CORE_LEN'].expression='25'


ParameterGeom['MAGNET_LENGTH'].expression='20'


ParameterGeom['MAGNET_LENGTH'].expression='21'


ParameterGeom['MAGNET_THICK_B'].expression='15'


ParameterGeom['MAGNET_THICK_B'].expression='20'


ParameterGeom['MAGNET_THICK_B'].expression='25'


ParameterGeom['MAGNET_THICK_B'].expression='20'


ParameterGeom['ROTOR_CORE_LEN'].expression='27.5'


ParameterGeom['MAGNET_LENGTH'].expression='22'


ParameterGeom['MAGNET_LENGTH'].expression='23'


ParameterGeom['MAGNET_LENGTH'].expression='25'


ParameterGeom['MAGNET_LENGTH'].expression='24'


ParameterGeom['ROTOR_TIP_GAP'].expression='5'


ParameterGeom['ROTOR_TIP_DEPTH'].expression='1.5'


ParameterGeom['ROTOR_TIP_DEPTH'].expression='2'


ParameterGeom['MAGNET_LENGTH'].expression='23.5'


ParameterGeom['MAGNET_THICK_B'].expression='22'


ParameterGeom['MAGNET_THICK_A'].expression='20'


saveProject()

deleteMesh()

ParameterGeom['MAGNET_LENGTH'].name='MAGNET_LEN'


saveProject()

ParameterGeom['MAGNET_THICK_B'].expression='5'


ParameterGeom['MAGNET_THICK_A'].expression='10'


ParameterGeom['ROTOR_DIA'].name='ROT_DIA'


ParameterGeom['ROTOR_CORE_LEN'].name='ROT_CORE_LEN'


ParameterGeom['ROTOR_TIP_DEPTH'].name='ROT_TIP_DEPTH'


ParameterGeom['ROTOR_TIP_GAP'].name='ROT_TIP_GAP'


ParameterGeom['ROT_TIP_DEPTH'].name='ROT_TIP_DEP'


lastInstance = ParameterGeom(name='ROT_DIA_INT',
              expression='ROT_DIA-ROT_CORE_LEN')

ParameterGeom['ROT_DIA_INT'].name='ROT_DIA_IN'


ParameterGeom['ROT_DIA'].name='ROT_DIA_OUT'


ParameterGeom['ROT_DIA_IN'].name='ROT_DIA_INT'


Point[262].uvw=['ROT_DIA_OUT/2-ROT_TIP_DEP',
                'Atan2(MAGNET_THICK_A/2,ROT_DIA_OUT/2-ROT_TIP_DEP)',
                '0']


Point[262].uvw=['ROT_DIA_OUT/2-ROT_TIP_DEP',
                'Atan2d(MAGNET_THICK_A/2,ROT_DIA_OUT/2-ROT_TIP_DEP)',
                '0']


Point[263].uvw=['ROT_DIA_OUT/2-ROT_TIP_DEP',
                '-Atan2d(MAGNET_THICK_A/2,ROT_DIA_OUT/2-ROT_TIP_DEP)',
                '0']


result = PointCoordinates[262].computePointDistance(point=[Point[263]])

Point[263].uvw=['(ROT_DIA_OUT/2-ROT_TIP_DEP)/(Atan2d(MAGNET_THICK_A/2,ROT_DIA_OUT/2-ROT_TIP_DEP))',
                '-Atan2d(MAGNET_THICK_A/2,ROT_DIA_OUT/2-ROT_TIP_DEP)',
                '0']


ParameterGeom['ROT_DIA_INT'].name='ROT_DIA_I'


ParameterGeom['ROT_DIA_OUT'].name='ROT_DIA_O'


ParameterGeom['ROT_DIA_I'].name='ROT_D_I'


ParameterGeom['ROT_DIA_O'].name='ROT_D_O'


Point[263].uvw=['(ROT_D_O/2-ROT_TIP_DEP)/Cosd((Atan2d(MAGNET_THICK_A/2,ROT_D_O/2-ROT_TIP_DEP)))',
                '-Atan2d(MAGNET_THICK_A/2,ROT_D_O/2-ROT_TIP_DEP)',
                '0']


ParameterGeom['MAGNET_THICK_A'].name='MAG_THIC_A'


ParameterGeom['MAGNET_LEN'].name='MAG_LEN'


ParameterGeom['MAGNET_THICK_B'].name='MAG_THIC_B'


saveProject()

Point[262].uvw=['(ROT_D_O/2-ROT_TIP_DEP)/Cosd((Atan2d(MAG_THIC_A/2,ROT_D_O/2-ROT_TIP_DEP)))',
                'Atan2d(MAG_THIC_A/2,ROT_D_O/2-ROT_TIP_DEP)',
                '0']


saveProject()

lastInstance = ParameterGeom(name='ROT_TIP_REV_LEN',
              expression='ROT_D_O/2-ROT_TIP_DEP-MAG_LEN')

ParameterGeom['ROT_TIP_REV_LEN'].expression='ROT_D_O/2-ROT_TIP_DEP-MAG_LEN-ROT_D_I/2'


ParameterGeom['ROT_TIP_REV_LEN'].name='ROT_TIP_REV'


startMacroTransaction()
ParameterGeom['ROT_TIP_REV'].expression='ROT_D_O/2-ROT_TIP_DEP-MAG_LEN'

ParameterGeom['ROT_TIP_REV'].name='ROT_MAG_BEG'

endMacroTransaction()

Point[265].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)',
                '0']


Point[264].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                '-MAG_THIC_B/2',
                '0']


Point[264].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                '-Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)',
                '0']


saveProject()

saveProject()

Point[261].uvw=['ROT_D_O/2-ROT_TIP_DEP',
                'Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP)',
                '0']


Point[261].uvw=['(ROT_D_O/2-ROT_TIP_DEP)/Cosd(Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP))',
                'Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP)',
                '0']


Point[246].uvw=['(ROT_D_O/2-ROT_TIP_DEP)/Cosd(Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP))',
                '-ROT_TIP_GAP/2',
                '0']


Point[246].uvw=['(ROT_D_O/2-ROT_TIP_DEP)/Cosd(Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP))',
                '-Atan2d(ROT_TIP_GAP/2,ROT_D_O/2-ROT_TIP_DEP)',
                '0']


Point[243].uvw=['ROT_D_O/2',
                'Atan2d(ROT_TIP_GAP/2,ROT_D_O/2)',
                '0']


Point[245].uvw=['ROT_D_O/2',
                '-Atan2d(ROT_TIP_GAP/2,ROT_D_O/2)',
                '0']


saveProject()

result = PointPropagated[276].computePointDistance(point=[Point[273]])

result = PointPropagated[275].computePointDistance(point=[Point[274]])

ParameterGeom['ROT_TIP_GAP'].expression='4'


saveProject()

meshFaces()

deleteMesh()

saveProject()

closeProject()

exit()
