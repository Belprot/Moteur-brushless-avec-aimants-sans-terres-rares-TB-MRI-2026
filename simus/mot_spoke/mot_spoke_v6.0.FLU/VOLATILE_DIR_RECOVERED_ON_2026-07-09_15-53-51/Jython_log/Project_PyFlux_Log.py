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

#! Thu Jul 09 15:16:04 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.0.FLU')

PointCoordinates[276].delete()
PointCoordinates[277].delete()
PointCoordinates[273].delete()
LineSegment[331].delete()
LineSegment[332].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[264]],
            nature=Nature['STANDARD'])

LineArcPivotCoord[333].delete()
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


lastInstance = PointCoordinates(color=Color['Pink_Dark'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'],
                 mesh=MeshPoint['MAGNET'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[268],
                            Point[276]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[269],
                            Point[268]],
                  nature=Nature['STANDARD'])

LineSegment[335].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROT_MAG_BEG/Cosd(Atan2d(ROT_BEG_GAP/2,ROT_MAG_BEG))-OFST_A',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[277],
                            Point[269]],
                  nature=Nature['STANDARD'])

Point[277].color=Color['Red_Dark']


saveProject()

ParameterGeom['OFST_A'].expression='2'


saveProject()

saveProject()

ParameterGeom['MAG_THIC_A'].expression='5'


ParameterGeom['MAG_THIC_B'].expression='5'


ParameterGeom['ROT_BEG_GAP'].expression='3.5'


ParameterGeom['ROT_BEG_GAP'].expression='3'


ParameterGeom['ROT_BEG_GAP'].expression='2'


ParameterGeom['ROT_BEG_GAP'].expression='2.5'


Point[277].color=Color['Pink_Dark']


PointCoordinates[244,270,271,241,277,275,273,269,272,268,274,276,366,265,264,365].mesh=MeshPoint['MAGNET']


LineSegment[322].delete()
LineSegment[323].delete()
LineSegment[280].delete()
LineSegment[279].delete()
PointCoordinates[274].delete()
PointCoordinates[272].delete()
PointCoordinates[273].delete()
PointCoordinates[275].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[277]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[277],
                      Point[365]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[244],
                      Point[276]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[276],
                      Point[366]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[264],
                      Point[263]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[265]],
            nature=Nature['STANDARD'])

saveProject()

buildFaces()

result = FaceAutomatic[8,67,66,65,68,64].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[8,65,98,69,99,100,71,101,72,102,103,73,74,104,75,105,76,106,77].region=RegionFace['ROTOR_IRON']


Face[70].region=RegionFace['ROTOR_IRON']


saveProject()

Face[67].region=RegionFace['MAGNET_1']


Face[86].region=RegionFace['MAGNET_2']


Face[85].region=RegionFace['MAGNET_3']


Face[84].region=RegionFace['MAGNET_4']


Face[83].region=RegionFace['MAGNET_5']


Face[82].region=RegionFace['MAGNET_6']


Face[81].region=RegionFace['MAGNET_7']


Face[80].region=RegionFace['MAGNET_8']


Face[79].region=RegionFace['MAGNET_9']


Face[78].region=RegionFace['MAGNET_10']


saveProject()

result = PointCoordinates[244].computePointDistance(point=[Point[402]])

ParameterGeom['MAG_LEN'].expression='22'


ParameterGeom['OFST_A'].expression='1'


saveProject()

FaceAutomatic[89,88,87,66,97,95,96,92,91,90,118,119,120,121,122,123,124,64,116,117,126,109,110,111,112,113,114,115,68,107,108].region=RegionFace['MOBILE_AIR']


result = RegionFace['MOBILE_AIR'].clone(name='NON_MAG_MAT')

RegionFace['NON_MAG_MAT'].color=Color['Green_Dark']


FaceAutomatic[117,118,119,110,120,111,121,112,108,109,107,116,68,64,124,115,123,114,122,113].region=RegionFace['NON_MAG_MAT']


saveProject()

ParameterGeom['ROT_TIP_DEP'].expression='1.5'


saveProject()

saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.0.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

buildFaces()

result = checkGeometry()

meshDomain()

saveProject()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.0.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Face[125].region=RegionFace['MOBILE_AIR']


saveProject()

meshDomain()

Scenario['600RPM_5_65A'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.0.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

MeshPoint['MAGNET'].value='1'


meshDomain()

saveProject()

saveProject()

deleteMesh()

