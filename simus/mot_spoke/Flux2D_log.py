#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.FLU')

saveProjectAs('mot_spoke_v6.2.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_A',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRSROT'].deleteForce()
FaceAutomatic[7].delete()
deleteMesh()

FaceAutomatic[7,67,64,68,66].deleteForce()
PointCoordinates[268].delete()
LineSegment[335].delete()
LineSegment[331].delete()
LineSegment[285].delete()
LineSegment[332,334].delete()
LineArcPivotCoord[333].delete()
saveProject()

Point[274].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                'BETA_DEG/2',
                '0']


Point[275].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                '-BETA_DEG/2',
                '0']


PointCoordinates[272].delete()
PointCoordinates[273].delete()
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

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[269],
                            Point[268]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[268]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[269]],
            nature=Nature['STANDARD'])

result = checkGeometry()

buildFaces()

healGeometry()

buildFaces()

result = checkGeometry()

saveProject()

saveProject()

buildFaces()

result = FaceAutomatic[65,66,68,67,69,64].propagate(transformation=Transf['TRSROT_A'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

saveProject()

lastInstance = RegionFace(name='NON_MAG_MAT',
           magneticTransient2D=MagneticTransient2DFaceVacuum(),
           visibility=Visibility['VISIBLE'],
           color=Color['Green_Dark'])

buildFaces()

FaceAutomatic[67,69,106,115,105,114,104,113,103,102,112,111,101,110,109,108,100,99,98,107].region=RegionFace['ROTOR_IRON']


FaceAutomatic[117,125,118,119,120,121,122,123,124,64,116].region=RegionFace['MOBILE_AIR']


Face[126].region=RegionFace['MOBILE_AIR']


FaceAutomatic[89,79,88,80,87,78,68,86,97,85,96,95,84,92,83,82,91,90,81].region=RegionFace['NON_MAG_MAT']


Face[65].region=RegionFace['MAGNET_1']


Face[65].color=Color['Turquoise']


Face[77].region=RegionFace['MAGNET_2']


Face[65].color=Color['Yellow']


Face[7].region=RegionFace['MAGNET_10']


Face[70].region=RegionFace['MAGNET_9']


Face[71].region=RegionFace['MAGNET_8']


Face[71].color=Color['Turquoise']


Face[72].region=RegionFace['MAGNET_7']


Face[73].region=RegionFace['MAGNET_6']


Face[74].region=RegionFace['MAGNET_5']


Face[74].color=Color['Turquoise']


Face[75].region=RegionFace['MAGNET_4']


Face[76].region=RegionFace['MAGNET_3']


Face[71].color=Color['Magenta']


Face[74].color=Color['Yellow']


saveProject()

saveProject()

Face[66].region=RegionFace['MAGNET_6']


Face[66].color=Color['Turquoise']


saveProject()

Face[73].color=Color['Yellow']


Face[73].color=Color['Magenta']


saveProject()

saveProjectAs('mot_spoke_v6.2.FLU')

meshDomain()

saveProject()

RegionFace['NON_MAG_MAT'].mechanicalSet=MechanicalSet['ROTOR']


saveProject()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.FLU')

displayIsovalues()

displayArrows()

displayArrows()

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

displayArrows()

displayArrows()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

Face[66].region=RegionFace['NON_MAG_MAT']


saveProject()

ParameterGeom['ROT_TIP_DEP'].expression='1.5'


ParameterGeom['ROT_TIP_DEP'].expression='1.2'


saveProject()

saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.FLU')

displayIsovalues()

displayIsolines()

displayIsolines()

saveProject()

saveProjectAs('mot_spoke_v6.2.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[334]],
            nature=Nature['STANDARD'])

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_B',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRSROT_A'].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[366]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[365]],
            nature=Nature['STANDARD'])

buildFaces()

FaceAutomatic[72,71].region=RegionFace['NON_MAG_MAT']


saveProject()

FaceAutomatic[8,70].region=RegionFace['ROTOR_IRON']


result = FaceAutomatic[68,71,72,66,70,8,65,64].propagate(transformation=Transf['TRSROT_B'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[109,118,110,119,111,120,112,121,113,122,114,115,123,124,116,125,117,126].region=RegionFace['ROTOR_IRON']


Face[135].region=RegionFace['MAGNET_2']


Face[135].color=Color['Turquoise']


Face[134].region=RegionFace['MAGNET_3']


Face[133].region=RegionFace['MAGNET_4']


Face[133].color=Color['Turquoise']


Face[132].region=RegionFace['MAGNET_5']


Face[132].color=Color['Turquoise']


Face[131].region=RegionFace['MAGNET_6']


Face[130].region=RegionFace['MAGNET_7']


Face[129].region=RegionFace['MAGNET_8']


Face[128].region=RegionFace['MAGNET_9']


Face[127].region=RegionFace['MAGNET_10']


Face[132].color=Color['Yellow']


FaceAutomatic[135,133].color=Color['Magenta']


FaceAutomatic[73,102,81,101,91,69,80,90,67,100,89,88,108,79,99,87,78,107,98,86,77,106,85,97,76,105,96,84,75,104,95,83,74,103,92,82].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[140,145,139,138,129,137,136,64,144,143,142,141].region=RegionFace['MOBILE_AIR']


saveProject()

Face[129].region=RegionFace['MAGNET_8']


Face[129].color=Color['Turquoise']


Face[129].color=Color['Magenta']


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.1.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='MAG',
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
                     group=[Groupspatial['MAG']])

displayIsovalues()

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['600RPM_5_65A'],
                  parameterValue=['CURRENT=5.65',
                                  'SPEED=600.0',
                                  'POS_INI=-24.0',
                                  'TIME=0.0'])

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='7'


ParameterGeom['MAG_THIC_A'].expression='5'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.1.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

Face[146].region=RegionFace['MOBILE_AIR']


ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_A'].expression='7'


meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.1.FLU')

displayIsovalues()

displayArrows()

displayArrows()

displayIsolines()

displayIsolines()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_5'],
                            RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

saveProject()

ParameterGeom['MAG_LEN'].expression='2'


ParameterGeom['MAG_LEN'].expression='20'


ParameterGeom['MAG_LEN'].expression='21'


ParameterGeom['MAG_LEN'].expression='22'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='2'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='1'


ParameterGeom['ROT_TIP_DEP'].expression='1.7'


saveProject()

ParameterGeom['MAG_THIC_A'].expression='8'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.2.1.FLU')

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_8'],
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

displayIsovalues()

displayIsolines()

displayArrows()

saveProjectAs('mot_spoke_v6.3.FLU')

displayArrows()

saveProject()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_A',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_C',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT_D',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRSROT_B'].deleteForce()
ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='6'


ParameterGeom['MAG_THIC_B'].expression='5'


lastInstance = ParameterGeom(name='FLUX_BAR_LEN',
              expression='5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[272].color=Color['Pink_Dark']


lastInstance = ParameterGeom(name='FLUX_BAR_THI',
              expression='2')

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[265]],
            nature=Nature['STANDARD'])

LineSegment[333].delete()
LineSegment[333].deleteForce()
LineSegment[334].delete()
LineSegment[334].deleteForce()
LineArcPivotCoord[332,285].deleteForce()
LineArcPivotCoord[331].delete()
buildFaces()

LineSegment[330].delete()
LineSegment[330].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[366],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

Point[273].color=Color['Pink_Dark']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[273]],
            nature=Nature['STANDARD'])

buildFaces()

LineSegment[329].deleteForce()
saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[365],
                      Point[273]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[248],
                      Point[273]],
            nature=Nature['STANDARD'])

LineSegment[338].delete()
LineSegment[338].deleteForce()
LineSegment[339].delete()
buildFaces()

saveProject()

saveProject()

closeProject()

exit()
