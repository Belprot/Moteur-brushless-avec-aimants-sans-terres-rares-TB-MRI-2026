#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.31.FLU')

deleteMesh()

PointCoordinates[9,8,13,12].color=Color['Red']


deleteMesh()

lastInstance = TransfRotation3AnglesPivotCoord(name='A_ROTATION_STATOR',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='ALPHA_DEG'))

TransfRotation3AnglesPivotPoint['ROTATION_STATOR'].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[1],
                      Point[2]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[2],
                      Point[7]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[3],
                      Point[6]],
            nature=Nature['STANDARD'])

buildFaces()

result = PointCoordinates[9].computePointDistance(point=[Point[8]])

result = PointCoordinates[12].computePointDistance(point=[Point[13]])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[141],
                            Point[142]],
                  nature=Nature['STANDARD'])

PointCoordinates[135].deleteForce()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[138],
                            Point[169]],
                  nature=Nature['STANDARD'])

buildFaces()

result = FaceAutomatic[5].propagate(transformation=Transf['ROTATION_ROTOR'],
          repetitionNumber=11,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

InfiniteBox['InfiniteBoxDisc'].DISCOID=['2*(S1+S2+S3)',
                                        '2*(S1+S2+S3)+20']


InfiniteBox['InfiniteBoxDisc'].DISCOID=['2*(S1+S2+S3)',
                                        '2*(S1+S2+S3)+30']


lastInstance = CoordSysCylindrical(name='stator_cbn',
                    parentCoordSys=Local(coordSys=CoordSys['XY1']),
                    origin=['0',
                            '0'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

saveProjectAs('aaaa.FLU')

lastInstance = ParameterGeom(name='dent_ep',
              expression='5')

lastInstance = ParameterGeom(name='Stator_dia',
              expression='125')

lastInstance = ParameterGeom(name='Stator_ep_culasse',
              expression='5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE',
                      'Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE',
                      '-Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE))'],
                 nature=Nature['STANDARD'])

ParameterGeom(name='dent_long',
              expression='10')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG',
                      'Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE-dent_long))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR_CBN'],
                 uvw=['STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG',
                      '-Asind(0.5*DENT_EP/(STATOR_DIA/2-STATOR_EP_CULASSE-DENT_LONG))'],
                 nature=Nature['STANDARD'])

ParameterGeom['DENT_EP'].expression='6'


ParameterGeom['DENT_EP'].expression='4'


ParameterGeom['STATOR_EP_CULASSE'].expression='10'


saveProject()

closeProject()

exit()
