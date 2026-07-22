#! Flux2D 25.0
#! Fri Jul 10 09:26:39 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.2.1.FLU')

saveProjectAs('mot_spoke_v6.3.1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

saveProject()

lastInstance = TransfRotation3AnglesPivotCoord(name='TRS_ROTOR',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['TRSROT_B'].deleteForce()
ParameterGeom['MAG_THIC_B'].expression='5'


ParameterGeom['MAG_THIC_A'].expression='5'


FaceAutomatic[8].delete()
FaceAutomatic[65,70,64,68,66,71,72].delete()
lastInstance = ParameterGeom(name='FLUX_BAR_LEN',
              expression='5')

lastInstance = ParameterGeom(name='OFST_B',
              expression='1')

lastInstance = ParameterGeom(name='OFST_C',
              expression='1')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                      'Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG-OFST_A)+OFST_B'],
                 nature=Nature['STANDARD'])

ParameterGeom['OFST_C'].expression='2'


ParameterGeom['OFST_B'].expression='5'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      'BETA_DEG/2-OFST_C'],
                 nature=Nature['STANDARD'])

ParameterGeom['OFST_C'].expression='1'


LineSegment[338].delete()
LineSegment[339].delete()
LineSegment[330].delete()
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

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[273],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[276],
                      Point[272]],
            nature=Nature['STANDARD'])

PointCoordinates[366].delete()
LineSegment[330].delete()
LineSegment[335].delete()
PointCoordinates[366].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[274],
                      Point[272]],
            nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                      '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG-OFST_A)+OFST_B'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                      '-Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG-OFST_A)-OFST_B'],
                 nature=Nature['STANDARD'])

PointCoordinates[277].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(MAG_THIC_B/2,ROT_MAG_BEG))+FLUX_BAR_LEN',
                      '-BETA_DEG/2+OFST_C'],
                 nature=Nature['STANDARD'])

PointCoordinates[365].delete()
LineSegment[329].delete()
LineSegment[337].delete()
PointCoordinates[365].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[275],
                      Point[277]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[277],
                      Point[248]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[279],
                      Point[278]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[277],
                      Point[279]],
            nature=Nature['STANDARD'])

saveProject()

result = checkGeometry()

healGeometry()

result = checkGeometry()

LineArcPivotCoord[342].delete()
LineArcPivotCoord[331].delete()
LineArcPivotCoord[332].delete()
saveProject()

PointCoordinates[272,276,273,278,277,279].mesh=MeshPoint['MAGNET']


PointCoordinates[272,273,276,278,279,277].color=Color['Pink_Dark']


saveProject()

buildFaces()

result = FaceAutomatic[8,67,65,66,64].propagate(transformation=Transf['TRS_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

meshDomain()

deleteMesh()

FaceAutomatic[8,86,65,76,96,75,95,74,73,91,92,72,90,71,89,70,88,69,87,68].region=RegionFace['ROTOR_IRON']


FaceAutomatic[109,108,107,106,64,114,113,112,111,110].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[101,100,102,103,104,105,66,97,98,99,115].region=RegionFace['MOBILE_AIR']


Face[67].region=RegionFace['MAGNET_1']


Face[67].color=Color['Turquoise']


Face[85].region=RegionFace['MAGNET_2']


Face[85].color=Color['Turquoise']


Face[84].region=RegionFace['MAGNET_3']


Face[83].region=RegionFace['MAGNET_4']


Face[82].region=RegionFace['MAGNET_5']


Face[81].region=RegionFace['MAGNET_6']


Face[80].region=RegionFace['MAGNET_7']


Face[79].region=RegionFace['MAGNET_8']


Face[78].region=RegionFace['MAGNET_9']


Face[77].region=RegionFace['MAGNET_10']


saveProject()

Face[67].color=Color['Yellow']


Face[85].color=Color['Magenta']


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.3.1.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

Face[116].region=RegionFace['MOBILE_AIR']


meshDomain()

saveProject()

Scenario['600RPM_5_65A'].solve(projectName='mot_spoke_v6.3.1.FLU')

displayIsolines()

displayIsovalues()

lastInstance = GroupRegionFace(name='MAGs',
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
                     group=[Groupspatial['MAGS']])

displayIsolines()

displayIsolines()

displayIsolines()

displayIsovalues()

Scenario['600RPM_5_65A'].deleteAllResults()

deleteMesh()

ParameterGeom['FLUX_BAR_LEN'].name='FLU_BAR_LEN'


ParameterGeom['OFST_B'].name='FLU_BEG_THI : inverse'


ParameterGeom['OFST_A'].expression='2'


ParameterGeom['OFST_C'].name='FLU_BAR_TIP_THI'


ParameterGeom['FLU_BEG_THI'].name='FLU_BAR_BEG_THI : inverse'


ParameterGeom['FLU_BAR_LEN'].expression='7'


ParameterGeom['FLU_BAR_LEN'].expression='10'


ParameterGeom['FLU_BAR_LEN'].expression='8'


ParameterGeom['FLU_BAR_BEG_THI'].expression='4'


ParameterGeom['FLU_BAR_BEG_THI'].expression='2'


saveProject()

ParameterGeom['MAG_THIC_A'].expression='6'


ParameterGeom['MAG_THIC_A'].expression='7'


saveProject()

meshDomain()

#! Fri Jul 10 09:47:56 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.3.1.FLU')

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

