#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.1.FLU')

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

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='5'


ParameterGeom['MAG_THIC_B'].expression='4'


ParameterGeom['MAG_THIC_B'].expression='5'


ParameterGeom['FLU_BAR_BEG_THI'].expression='4'


ParameterGeom['MAG_LEN'].expression='20'


saveProject()

deleteMesh()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.1.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='7'


ParameterGeom['FLU_BAR_BEG_THI'].expression='5'


ParameterGeom['FLU_BAR_BEG_THI'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='7'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.1.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('mot_spoke_v6.3.FLU')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='9'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

result = Scenario['600RPM_5_65A'].clone(name='600RPM_11_3A')

startMacroTransaction()
Scenario['600RPM_11_3A'].pilots['CURRENT']=MonoValue(parameter=VariationParameter['CURRENT'],
                                                     value=11.3)
endMacroTransaction()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_LEN'].expression='18'


ParameterGeom['ROT_TIP_GAP'].expression='5'


ParameterGeom['MAG_THIC_B'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='10'


ParameterGeom['MAG_THIC_A'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='9'


ParameterGeom['FLU_BAR_BEG_THI'].expression='7'


ParameterGeom['FLU_BAR_BEG_THI'].expression='8'


ParameterGeom['FLU_BAR_BEG_THI'].expression='9'


ParameterGeom['FLU_BAR_LEN'].expression='15'


checkMesh()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.3.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

Scenario['600RPM_11_3A'].deleteAllResults()

deleteMesh()

ParameterGeom['ROT_BEG_GAP_DEPT'].expression='2'


ParameterGeom['ROT_TIP_DEP'].expression='2'


ParameterGeom['ROT_TIP_DEP'].expression='2.5'


saveProject()

checkMesh()

meshDomain()

Scenario(name='Flux_barrier')

startMacroTransaction()

Scenario['Flux_barrier'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.001,
                                                                                  stepNumber=2)]))

Scenario['Flux_barrier'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                  value=5.65))

Scenario['Flux_barrier'].addPilot(pilot=MultiValues(parameter=VariationParameter['FLU_BAR_LEN'],
                                                    intervals=[IntervalStepValue(minValue=0.0,
                                                                                 maxValue=15.0,
                                                                                 stepValue=5.0)]))

Scenario['Flux_barrier'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                  value=600.0))

endMacroTransaction()

Scenario['Flux_barrier'].printConfiguration(mode=-1)

meshDomain()

Scenario['FLUX_BARRIER'].solve(projectName='mot_spoke_v6.3.FLU')

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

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

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=5.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=10.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=15.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

selectCurrentStep(activeScenario=Scenario['FLUX_BARRIER'],
                  parameterValue=['FLU_BAR_LEN=0.0',
                                  'CURRENT=5.65',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsolines()

saveProjectAs('mot_spoke_v6.4.FLU')

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_1',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_2',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_3',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_4',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR_5',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR'].deleteForce()
FaceAutomatic[8].delete()
FaceAutomatic[67].delete()
FaceAutomatic[66].delete()
FaceAutomatic[65].delete()
FaceAutomatic[64].delete()
LineSegment[333].delete()
LineSegment[334].delete()
LineSegment[282].delete()
LineSegment[283].delete()
LineSegment[339].delete()
LineSegment[337].delete()
LineSegment[341].delete()
LineSegment[340].delete()
PointCoordinates[276].delete()
PointCoordinates[279].delete()
PointCoordinates[272].delete()
PointCoordinates[277].delete()
LineSegment[330].delete()
LineSegment[338].delete()
LineSegment[335].delete()
LineSegment[329].delete()
PointCoordinates[277].delete()
PointCoordinates[272].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[274],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[275],
                      Point[248]],
            nature=Nature['STANDARD'])

ParameterGeom['MAG_LEN'].expression='15'


ParameterGeom['MAG_THIC_B'].expression='9'


PointCoordinates[261].delete()
PointCoordinates[261].deleteForce()
PointCoordinates[246].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[263]],
            nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='SP_1',
              expression='0.5')

lastInstance = ParameterGeom(name='SP_2',
              expression='0.5')

ParameterGeom['MAG_THIC_A'].name='MAG_TH_A'


ParameterGeom['MAG_THIC_B'].name='MAG_TH_B'


ParameterGeom['ROT_D_I'].name='R_D_I'


ParameterGeom['ROT_BEG_GAP'].name='R_BEG_GAP'


ParameterGeom['ROT_BEG_GAP_DEPT'].name='R_BEG_GAP_DEPT'


ParameterGeom['ROT_CORE_LEN'].name='R_CORE_LEN'


ParameterGeom['ROT_D_O'].name='R_D_O'


ParameterGeom['ROT_MAG_BEG'].name='R_MAG_BEG'


ParameterGeom['ROT_TIP_DEP'].name='R_TIP_DEP'


ParameterGeom['ROT_TIP_GAP'].name='R_TIP_GAP'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-R_TIP_DEP+SP_1)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)))',
                      'Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_D_O/2-R_TIP_DEP+SP_1)/Cosd((Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)))',
                      '-Atan2d(MAG_TH_A/2,R_D_O/2-R_TIP_DEP+SP_1)'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[246]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[263],
                      Point[261]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[261]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_MAG_BEG/Cosd(Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2))',
                      'Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2)'],
                 nature=Nature['STANDARD'])

Point[272].uvw=['(R_MAG_BEG-SP_2)/Cosd(Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2))',
                'Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2)',
                '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[272]],
            nature=Nature['STANDARD'])

Point[272].uvw=['(R_MAG_BEG-SP_2)/Cosd(Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2))',
                '-Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2)',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['(R_MAG_BEG-SP_2)/Cosd(Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2))',
                      'Atan2d(MAG_TH_B/2,R_MAG_BEG-SP_2)'],
                 nature=Nature['STANDARD'])

LineSegment[330].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[276],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[264]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[243]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[261],
                      Point[245]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[269],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='SP_3',
              expression='3')

lastInstance = ParameterGeom(name='SP_4',
              expression='1')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3-SP_4',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

ParameterGeom['SP_4'].expression='4'


lastInstance = ParameterGeom(name='ANG_FL_BAR',
              expression='30')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3-SP_4',
                      '-BETA_DEG/2+ANG_FL_BAR/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[280].delete()
ParameterGeom['ANG_FL_BAR'].delete()
lastInstance = ParameterGeom(name='ANG_FL_BAR',
              expression='30')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3',
                      '-BETA_DEG/2+ANG_FL_BAR/(R_D_O/2-SP_3)'],
                 nature=Nature['STANDARD'])

Point[280].uvw=['R_D_O/2-SP_3',
                '-BETA_DEG/2+ANG_FL_BAR/(R_D_O/2-SP_3)*SP_4',
                '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[279],
                      Point[280]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[277],
                            Point[280]],
                  nature=Nature['STANDARD'])

ParameterGeom['SP_4'].expression='5'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3',
                      'BETA_DEG/2+ANG_FL_BAR/(R_D_O/2-SP_3)*SP_4'],
                 nature=Nature['STANDARD'])

Point[281].uvw=['R_D_O/2-SP_3',
                'BETA_DEG/2-ANG_FL_BAR/(R_D_O/2-SP_3)*SP_4',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_D_O/2-SP_3-SP_4',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[283],
                      Point[281]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[281],
                            Point[282]],
                  nature=Nature['STANDARD'])

saveProject()

ParameterGeom['OFST_A'].expression='1'


ParameterGeom['OFST_A'].expression='2'


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[273],
                            Point[274]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[275],
                            Point[278]],
                  nature=Nature['STANDARD'])

saveProject()

saveProject()

result = checkGeometry()

healGeometry()

result = checkGeometry()

ParameterGeom['OFST_A'].expression='2.5'


ParameterGeom['R_BEG_GAP'].expression='5'


ParameterGeom['R_BEG_GAP'].expression='2'


PointCoordinates[273].deleteForce()
PointCoordinates[278].deleteForce()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[268],
                            Point[274]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[275],
                            Point[269]],
                  nature=Nature['STANDARD'])

ParameterGeom['R_BEG_GAP'].expression='5'


saveProject()

ParameterGeom['R_BEG_GAP_DEPT'].expression='3'


ParameterGeom['R_BEG_GAP_DEPT'].delete()
saveProject()

PointCoordinates[270].delete()
PointCoordinates[271].delete()
saveProject()

buildFaces()

startMacroTransaction()
PointCoordinates[276,272,283,282,281,280,277,279,261,246].color=Color['Pink_Dark']

PointCoordinates[276,272,283,282,281,280,277,279,261,246].mesh=MeshPoint['MAGNET']

endMacroTransaction()

saveProject()

result = FaceAutomatic[64,66,8,71,68,67,69,65,70].propagate(transformation=Transf['TRS_ROTOR_1'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

saveProject()

FaceAutomatic[8,65,137,90,138,91,139,92,140,95,141,96,142,97,143,98,144,99,145,100].region=RegionFace['ROTOR_IRON']


FaceAutomatic[64,72,73,74,75,76,77,78,79,80].region=RegionFace['NON_MAG_MAT']


Face[66].region=RegionFace['MAGNET_1']


Face[66].color=Color['Turquoise']


Face[89].region=RegionFace['MAGNET_2']


Face[88].region=RegionFace['MAGNET_3']


Face[87].region=RegionFace['MAGNET_4']


Face[86].region=RegionFace['MAGNET_5']


Face[85].region=RegionFace['MAGNET_6']


Face[84].region=RegionFace['MAGNET_7']


Face[83].region=RegionFace['MAGNET_8']


Face[82].region=RegionFace['MAGNET_9']


Face[81].region=RegionFace['MAGNET_10']


Face[66].color=Color['Yellow']


FaceAutomatic[156,148,102,112,121,111,120,110,119,147,101,129,130,128,69,136,135,134,133,132,131,84,146,71,68,67,70,109,118,127,154,108,117,126,153,107,116,125,152,106,115,124,151,105,114,123,155,150,104,122,113,149,103].region=RegionFace['MOBILE_AIR']


Face[84].region=RegionFace['MAGNET_7']


saveProject()

saveProject()

saveProject()

result = checkGeometry()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.4.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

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

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

checkMesh()

deleteMesh()

ParameterGeom['SP_3'].expression='2'


ParameterGeom['SP_4'].expression='7'


ParameterGeom['ANG_FL_BAR'].expression='20'


ParameterGeom['ANG_FL_BAR'].expression='15'


ParameterGeom['SP_4'].expression='10'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.4.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_2']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsolines()

displayIsovalues()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isolines/ColorPalette/nbColors=60'])

displayIsovalues()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isolines/MaxValue=0.15',
                                                   'Result/Isolines/ColorPalette/nbColors=34',
                                                   'Result/Isolines/MinValue=0.0'])

displayIsolines()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isovalues/MinValue=0.0',
                                                   'Result/Isovalues/ColorPalette/nbColors=15',
                                                   'Result/Isovalues/MaxValue=0.15'])

viewGeometry['MAINVIEW'].setProperties(properties=['Display/DefaultAbnormalArc=true',
                                                   'Display/DefaultShortLine=true',
                                                   'Display/DefaultAbnormalFace=true',
                                                   'Display/DefaultLineFaceIntersection=true',
                                                   'Display/DefaultLineLineSuperimposed=true',
                                                   'Display/Volume=true',
                                                   'Display/DefaultLineLineIntersection=true',
                                                   'Display/DefaultPointPointSuperimposed=true'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_LEN'].expression='17'


ParameterGeom['MAG_LEN'].expression='16'


ParameterGeom['SP_1'].expression='1'


ParameterGeom['SP_1'].expression='2'


ParameterGeom['SP_1'].expression='1'


ParameterGeom['SP_1'].expression='2'


ParameterGeom['SP_1'].expression='1'


ParameterGeom['SP_2'].expression='1'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.4.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_5']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

selectCurrentStep(activeScenario=Scenario['600RPM_11_3A'],
                  parameterValue=['CURRENT=11.3',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

displayIsovalues()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='600RPM_11_3A_1')

startMacroTransaction()

Scenario['600RPM_11_3A_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                      intervals=[IntervalStepValue(minValue=0.0,
                                                                                   maxValue=0.001,
                                                                                   stepValue=0.001)]))

Scenario['600RPM_11_3A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['CURRENT'],
                                                    value=11.3))

Scenario['600RPM_11_3A_1'].addPilot(pilot=MonoValue(parameter=VariationParameter['SPEED'],
                                                    value=600.0))

Scenario['600RPM_11_3A_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['SP_4'],
                                                      intervals=[IntervalStepValue(minValue=4.0,
                                                                                   maxValue=10.0,
                                                                                   stepValue=1.0)]))

endMacroTransaction()

Scenario['600RPM_11_3A_1'].printConfiguration(mode=-1)

deleteMesh()

ParameterGeom['SP_4'].expression='4'


VariationParameter['CURRENT'].referenceValue=5.65


meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.4.FLU')

startMacroTransaction()
Scenario['600RPM_11_3A_1'].name='TRIANGLE_FLUX'
endMacroTransaction()

Scenario['TRIANGLE_FLUX'].solve(projectName='mot_spoke_v6.4.FLU')

displayIsovalues()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isovalues/MinValue=0.0',
                                                   'Result/Isovalues/MaxValue=0.15'])

selectCurrentStep(activeScenario=Scenario['TRIANGLE_FLUX'],
                  parameterValue=['SP_4=4.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsolines()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['TRIANGLE_FLUX'],
                  parameterValue=['SP_4=7.0',
                                  'CURRENT=11.3',
                                  'SPEED=600.0',
                                  'TIME=0.001'])

displayIsovalues()

displayIsolines()

saveProjectAs('mot_spoke_v6.5.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['SP_4'].expression='6'


ParameterGeom['ANG_FL_BAR'].expression='40'


ParameterGeom['ANG_FL_BAR'].expression='45'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

viewGeometry['MAINVIEW'].setProperties(properties=['Result/Isovalues/MinValue=0.0',
                                                   'Result/Isovalues/MaxValue=0.15'])

displayIsovalues()

displayArrows()

displayArrows()

Scenario['600RPM_11_3A'].deleteAllResults()

deleteMesh()

ParameterGeom['SP_1'].expression='0.5'


ParameterGeom['SP_2'].expression='0.5'


ParameterGeom['SP_3'].expression='3'


ParameterGeom['MAG_TH_B'].expression='10'


saveProject()

meshDomain()

Scenario['600RPM_11_3A'].solve(projectName='mot_spoke_v6.5.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_TH_B'].expression='9'


TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].delete()
TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
FaceAutomatic[64].delete()
FaceAutomatic[8,68,67,70,65].delete()
FaceAutomatic[71,69,66].delete()
LineSegment[337,335,332].delete()
ParameterGeom['OFST_A'].expression='4'


ParameterGeom['R_BEG_GAP'].expression='10'


ParameterGeom['R_BEG_GAP'].expression='8'


ParameterGeom['R_BEG_GAP'].expression='2'


ParameterGeom['R_BEG_GAP'].expression='1.5'


ParameterGeom['OFST_A'].expression='1'


ParameterGeom['OFST_A'].name='MAG_GAP_DEP2'


LineSegment[330,331].delete()
PointCoordinates[276].delete()
PointCoordinates[272].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['R_MAG_BEG/Cosd(Atan2d(R_BEG_GAP/2,R_MAG_BEG))-MAG_GAP_DEP2',
                      'Atan2d(MAG_TH_B/2,R_MAG_BEG)'],
                 nature=Nature['STANDARD'])

PointCoordinates[270].delete()
ParameterGeom['MAG_GAP_DEP2'].expression='3'


saveProject()

printGraphicToFile(fileName='D:\TOPRINT.png',width=2000,height=1024)
saveProject()

saveProject()

closeProject()

exit()
