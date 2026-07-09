saveProjectAs('mot_spoke_v6.FLU')

#! Thu Jul 09 13:51:11 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].deleteForce()
lastInstance = TransfRotation3AnglesPivotCoord(name='PROPAGATION_ROTOR',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

FaceAutomatic[7].delete()
deleteMesh()

FaceAutomatic[65].delete()
FaceAutomatic[7].delete()
FaceAutomatic[64,66].delete()
saveProject()

ParameterGeom['MAG_THIC_A'].expression='8'


ParameterGeom['MAG_THIC_A'].expression='6'


lastInstance = ParameterGeom(name='OFST_A',
              expression='1')

Point[265].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+1',
                'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)',
                '0']


Point[265].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+1',
                'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG+1)',
                '0']


Point[264].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+1',
                '-Atan2d(MAG_THIC_B/2,ROT_MAG_BEG+1)',
                '0']


saveProject()

Point[265].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+OFST_A',
                'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG+OFST_A)',
                '0']


Point[264].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+OFST_A',
                '-Atan2d(MAG_THIC_B/2,ROT_MAG_BEG+OFST_A)',
                '0']


saveProject()

saveProject()

ParameterGeom['ROT_TIP_GAP'].expression='3'


LineSegment[282].delete()
LineSegment[283].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[243],
                      Point[262]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[245],
                      Point[263]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                      'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)'],
                 nature=Nature['STANDARD'])

Point[276].color=Color['Pink_Dark']


lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                      '-Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)'],
                 nature=Nature['STANDARD'])

saveProject()

saveProject()

saveProjectAs('mot_spoke_v6.0.FLU')

saveProjectAs('mot_spoke_v6.FLU')

buildFaces()

PointCoordinates[241,271,270,244,274,272,366,276,265,268,269,273,275,365,277,264].mesh=MeshPoint['MAGNET']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[264]],
            nature=Nature['STANDARD'])

buildFaces()

result = FaceAutomatic[67,7,64,68,66].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='Lines',
          regionPropagation='None')

buildFaces()

FaceAutomatic[77,81,85,89,95,99,103,71,7,70].region=RegionFace['ROTOR_IRON']


Face[72].region=RegionFace['MAGNET_10']


Face[75].region=RegionFace['MAGNET_9']


Face[79].region=RegionFace['MAGNET_8']


Face[83].region=RegionFace['MAGNET_7']


Face[87].region=RegionFace['MAGNET_6']


Face[91].region=RegionFace['MAGNET_5']


Face[97].region=RegionFace['MAGNET_4']


Face[101].region=RegionFace['MAGNET_3']


Face[105].region=RegionFace['MAGNET_2']


Face[67].region=RegionFace['MAGNET_1']


saveProject()

FaceAutomatic[110,82,109,78,108,74,66,68,107,116,115,104,114,100,96,113,112,90,86,111,69,65,73,64,106,102,98,92,88,84,80,76].region=RegionFace['MOBILE_AIR']


saveProject()

meshDomain()

TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].deleteForce()
lastInstance = TransfRotation3AnglesPivotCoord(name='TRSROT',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

deleteMesh()

result = FaceAutomatic[67,7,66,68,64].propagate(transformation=Transf['TRSROT'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[76,77,78,79,80,81,82,83,84,7].region=RegionFace['ROTOR_IRON']


FaceAutomatic[76,77,78,79,80,81,82,83,84,7].color=Color['Black']


Face[79].color=Color['Grey']


FaceAutomatic[95,104,66,68,85,96,86,97,87,98,99,88,100,89,101,90,102,91,103,92,113,64,105,106,107,108,109,110,111,112,114,115].region=RegionFace['MOBILE_AIR']


Face[8].region=RegionFace['MAGNET_10']


Face[75].region=RegionFace['MAGNET_9']


Face[75].region=RegionFace['MAGNET_2']


Face[65].region=RegionFace['MAGNET_9']


Face[69].region=RegionFace['MAGNET_8']


Face[70].region=RegionFace['MAGNET_7']


Face[71].region=RegionFace['MAGNET_6']


Face[72].region=RegionFace['MAGNET_5']


Face[73].region=RegionFace['MAGNET_4']


Face[74].region=RegionFace['MAGNET_3']


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.FLU')

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_1',
                regionface=[RegionFace['MAGNET_6'],
                            RegionFace['MAGNET_7'],
                            RegionFace['MAGNET_8'],
                            RegionFace['MAGNET_9'],
                            RegionFace['MAGNET_10'],
                            RegionFace['MAGNET_1'],
                            RegionFace['MAGNET_2'],
                            RegionFace['MAGNET_3'],
                            RegionFace['MAGNET_4'],
                            RegionFace['MAGNET_5']])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_1']])

displayIsolines()

saveProject()

displayIsolines()

saveProject()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['MAG_THIC_B'].expression='7'


ParameterGeom['MAG_THIC_B'].expression='5'


ParameterGeom['MAG_THIC_A'].expression='7'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.FLU')

displayIsovalues()

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['MAG_THIC_B'].expression='5.5'


ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_A'].expression='5.5'


ParameterGeom['OFST_A'].expression='1.5'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='0.5'


ParameterGeom['ROT_BEG_GAP_DEPT'].expression='1'


ParameterGeom['ROT_BEG_GAP'].expression='4'


ParameterGeom['ROT_BEG_GAP'].expression='3.5'


ParameterGeom['MAG_LEN'].expression='24'


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.FLU')

displayIsovalues()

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

saveProject()

displayIsovalues()

displayIsovalues()

lastInstance = GroupRegionFace(name='Groupspatial_2',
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

lastInstance = IsovalueSpatialGroup(name='ISOVAL_2',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['GROUPSPATIAL_2']])

displayIsovalues()

saveProject()

displayIsolines()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

ParameterGeom['MAG_LEN'].expression='23'


Point[268].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                'Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


Point[268].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                'Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG-OFST_A)',
                '0']


Point[269].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG)',
                '0']


Point[269].uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG-OFST_A)',
                '0']


Point[265].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                'Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)',
                '0']


Point[264].uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))',
                '-Atan2d(MAG_THIC_B/2,ROT_MAG_BEG)',
                '0']


saveProject()

saveProject()

saveProject()

ParameterGeom['OFST_A'].expression='1.9'


saveProject()

saveProject()

result = checkGeometry()

buildFaces()

result = checkGeometry()

ParameterGeom['OFST_A'].expression='1.5'


saveProject()

result = checkGeometry()

result = checkGeometry()

buildFaces()

healGeometry()

result = checkGeometry()

saveProject()

saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.FLU')

displayIsovalues()

saveProject()

displayIsovalues()

displayIsovalues()

displayIsovalues()

