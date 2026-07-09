#! Flux2D 25.0
#! Thu Jul 09 16:17:37 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.FLU')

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

#! Thu Jul 09 16:42:19 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.2.FLU')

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

displayIsovalues()

saveProject()

