#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v4.FLU\persistent\Jython_log\Project_PyFlux_Log_16.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Thu Jul 09 09:49:21 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE_2'],
                  parameterValue=['MAG_THIC_A=7.0',
                                  'MAG_THIC_B=3.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.005'])

result = Scenario['PARAM_MAGNET_SIZE_2'].clone(name='PARAM_MAGNET_SIZE_3')

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE_3'].pilots['MAG_THIC_A']=MultiValues(parameter=VariationParameter['MAG_THIC_A'],
                                                                 intervals=[IntervalStepValue(minValue=2.0,
                                                                                              maxValue=6.0,
                                                                                              stepValue=0.5)])
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

Scenario['PARAM_MAGNET_SIZE_3'].deleteAllResults()

saveProject()

Scenario['PARAM_MAGNET_SIZE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

Scenario['PARAM_MAGNET_SIZE_3'].deleteAllResults()

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE'],
                  parameterValue=['MAG_THIC_A=9.0',
                                  'MAG_THIC_B=4.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.005'])

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['PARAM_MAGNET_SIZE_2'],
                  parameterValue=['MAG_THIC_A=7.0',
                                  'MAG_THIC_B=1.0',
                                  'CURRENT=5.65',
                                  'POS_INI=-24.0',
                                  'SPEED=600.0',
                                  'TIME=0.0'])

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

startMacroTransaction()
Scenario['PARAM_MAGNET_SIZE_3'].pilots['MAG_THIC_A']=MultiValues(parameter=VariationParameter['MAG_THIC_A'],
                                                                 intervals=[IntervalStepValue(minValue=4.0,
                                                                                              maxValue=6.0,
                                                                                              stepValue=0.5)])
endMacroTransaction()

Scenario['PARAM_MAGNET_SIZE_3'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v4.FLU')

displayIsolines()

saveProjectAs('mot_spoke_v5.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

FaceAutomatic[75,99,109,76,100,110,77,101,111,78,112,102,79,103,113,80,114,104,81,115,105,82,106,116,107,67,65,7,108,83].delete()
FaceAutomatic[96,8,68,69,70,71,72,73,74,97,98].delete()
FaceAutomatic[64,84,85,86,87,88,89,90,91,92].delete()
FaceAutomatic[95].delete()
Line[343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478].delete()
LinePropagated[340,342,341,329,338,337,339,333,332,335,334].delete()
LinePropagated[336].delete()
LinePropagated[331].delete()
saveProject()

Point[268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,367,368,369,370,371,372,373,374].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[365],
                      Point[248]],
            nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='rot_beg_gap',
              expression='4')

ParameterGeom['ROT_BEG_GAP'].expression='3'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))',
                      'Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))',
                      '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_D_I))',
                      '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)'],
                 nature=Nature['STANDARD'])

Point[270].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_D_I/2))',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


Point[270].uvw=['ROT_D_I/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_D_I/2))',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


Point[270].uvw=['(ROT_D_I/2)/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_D_I/2))',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


PointCoordinates[270].delete()
ParameterGeom['ROT_CORE_LEN'].usedByWithName()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN',
                      '-Atan2d(ROT_BEG_GAP/2,ROT_D_O/2)'],
                 nature=Nature['STANDARD'])

Point[270].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


Point[270].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Sind((ROT_BEG_GAP/2)/ROT_D_I)',
                '0']


Point[270].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Sind((ROT_BEG_GAP/2)/(ROT_D_I/2))',
                '0']


Point[270].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '0',
                '0']


Point[270].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Sind((ROT_BEG_GAP/2)/(ROT_D_I/2))',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN',
                      '-Sind((ROT_BEG_GAP/2)/(ROT_D_I/2))+5'],
                 nature=Nature['STANDARD'])

PointCoordinates[270].delete()
Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Sind((ROT_BEG_GAP/2)/(ROT_D_I/2))',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                'Sind((ROT_BEG_GAP/2)/(ROT_D_I/2))',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                'Sind(ROT_BEG_GAP/2/ROT_D_I/2)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                'Sind(ROT_BEG_GAP/ROT_D_I)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind(ROT_BEG_GAP/ROT_D_I)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind(ROT_BEG_GAP/2/ROT_D_I/2)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/(ROT_D_I/2))',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/(ROT_D_I))',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind(ROT_BEG_GAP/2/ROT_D_I/2)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind(ROT_BEG_GAP/ROT_D_I/2)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/ROT_D_I/2)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/ROT_D_I)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asin((ROT_BEG_GAP/2)/ROT_D_I)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/ROT_D_I)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/ROT_D_I)',
                '0']


result = PointCoordinates[268].computePointDistance(point=[Point[269]])

Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/15)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/17)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/19)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/10)',
                '0']


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((1.5)/(ROT_D_O/2-ROT_CORE_LEN))',
                '0']


ParameterGeom['ROT_D_I'].usedByWithName()
ParameterGeom['ROT_D_I'].expression='ROT_D_O/2-ROT_CORE_LEN'


Point[271].uvw=['ROT_D_O/2-ROT_CORE_LEN',
                '-Asind((ROT_BEG_GAP/2)/(ROT_D_O/2-ROT_CORE_LEN))',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN',
                      'Asind((ROT_BEG_GAP/2)/(ROT_D_O/2-ROT_CORE_LEN))'],
                 nature=Nature['STANDARD'])

PointCoordinates[268,270,271,269].color=Color['Pink_Dark']


lastInstance = ParameterGeom(name='ROT_XX_DEPT',
              expression='2')

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN',
                      'Asind((ROT_BEG_GAP/2)/(ROT_D_I/2))'],
                 nature=Nature['STANDARD'])

PointCoordinates[272].delete()
lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT',
                      'Asind((ROT_BEG_GAP/2)/(ROT_D_O/2-ROT_CORE_LEN))'],
                 nature=Nature['STANDARD'])

ParameterGeom['ROT_XX_DEPT'].expression='1'


saveProject()

Point[272].uvw=['ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT',
                'Asind((ROT_BEG_GAP/2)/(ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT))',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT',
                      '-Asind((ROT_BEG_GAP/2)/(ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT))'],
                 nature=Nature['STANDARD'])

Point[273].color=Color['Pink_Dark']


lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_D_O/2-ROT_CORE_LEN+ROT_XX_DEPT',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[268]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[273],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[273],
                            Point[272]],
                  nature=Nature['STANDARD'])

saveProject()

saveProject()

LineSegment[285].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[268]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[269],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[269]],
            nature=Nature['STANDARD'])

saveProject()

buildFaces()

PointCoordinates[244,274,272,270,271,273,241,275,365,269,268,265,366,264].mesh=MeshPoint['MAGNET']


saveProject()

result = FaceAutomatic[65,7,66,64].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

saveProject()

ParameterGeom['MAG_LEN'].expression='23'


ParameterGeom['MAG_LEN'].expression='23.5'


FaceAutomatic[77,78,79,80,81,82,83,84,7,76].region=RegionFace['ROTOR_IRON']


FaceAutomatic[87,86,85,66,95,92,91,90,89,88].region=RegionFace['MOBILE_AIR']


Face[106].region=RegionFace['MOBILE_AIR']


FaceAutomatic[99,98,97,96,105,64,104,103,102,101,100].region=RegionFace['MOBILE_AIR']


Face[65].region=RegionFace['MAGNET_1']


Face[65].color=Color['Turquoise']


Face[75].region=RegionFace['MAGNET_2']


Face[75].color=Color['Turquoise']


Face[74].region=RegionFace['MAGNET_3']


Face[73].region=RegionFace['MAGNET_4']


Face[72].region=RegionFace['MAGNET_5']


Face[71].region=RegionFace['MAGNET_6']


Face[67].region=RegionFace['MAGNET_10']


Face[68].region=RegionFace['MAGNET_9']


Face[69].region=RegionFace['MAGNET_8']


Face[70].region=RegionFace['MAGNET_7']


Face[65].color=Color['Yellow']


Face[75].color=Color['Magenta']


saveProject()

ParameterGeom['MAG_THIC_A'].expression='8'


ParameterGeom['ROT_XX_DEPT'].expression='2'


ParameterGeom['ROT_CORE_LEN'].expression='30'


ParameterGeom['ROT_CORE_LEN'].expression='28'


ParameterGeom['MAG_THIC_B'].expression='5'


ParameterGeom['ROT_XX_DEPT'].name='ROT_BEG_GAP_DEPT'


ParameterGeom['ROT_BEG_GAP'].expression='4'


saveProject()

meshDomain()

saveProject()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsolines()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['ROT_BEG_GAP_DEPT'].expression='1'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsovalues()

displayIsolines()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['MAG_LEN'].expression='22'


ParameterGeom['MAG_LEN'].expression='23'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='2'


deleteMesh()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['CURRENT'],
                                                                             currentValue=5.65),
                                                           SetParameterFixed(paramEvol=VariationParameter['SPEED'],
                                                                             currentValue=600.0),
                                                           SetParameterFixed(paramEvol=VariationParameter['POS_INI'],
                                                                             currentValue=-24.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.001)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

displayIsolines()

displayIsolines()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['ROT_BEG_GAP_DEPT'].expression='0.3'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

meshDomain()

deleteMesh()

ParameterGeom['MAG_THIC_B'].expression='6'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='1'


ParameterGeom['ROT_BEG_GAP'].expression='3'


ParameterGeom['ROT_BEG_GAP'].expression='3.5'


ParameterGeom['ROT_BEG_GAP'].expression='4.5'


ParameterGeom['ROT_BEG_GAP'].expression='4.3'


ParameterGeom['MAG_THIC_A'].expression='10'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

lastInstance = GroupRegionFace(name='MAG',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['MAG']])

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

MeshPoint['MAGNET'].value='0.7'


ParameterGeom['ROT_TIP_DEP'].expression='2'


ParameterGeom['ROT_TIP_DEP'].expression='1.5'


ParameterGeom['ROT_TIP_DEP'].expression='2'


ParameterGeom['ROT_TIP_GAP'].expression='4'


ParameterGeom['ROT_TIP_GAP'].expression='5'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v5.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsolines()

saveProject()

