#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.FLU\persistent\Jython_log\Project_PyFlux_Log_0.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Mon May 04 23:16:34 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.FLU')

ParameterGeom['ALPHA_DEG'].expression='ALPHA*(360/(2*Pi()))'


saveProject()

saveProject()

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[9],
                            Point[8],
                            Point[5]],
                  nature=Nature['STANDARD'])

LineSegment[14].delete()
LineSegment[15].delete()
saveProject()

SymmetryYaxis['SymmetryYaxis_1'].delete()
saveProject()

LineSegment[1].delete()
result = Line[ALL].propagate(transformation=Transf['ROTATION'],
          repetitionNumber=11)

saveProjectAs('MSAP_v1.1.FLU')

lastInstance = InfiniteBoxDisc(DISCOID=['(S1+S2+S3)*2',
                         '(S1+S2+S3)*2+2'])

buildFaces()

saveProject()

#! Tue May 05 09:45:18 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.1.FLU')

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
lastInstance = ParameterGeom(name='THETA',
              expression='Pi()/5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['0',
                      '5'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='R1',
              expression='5')

lastInstance = ParameterGeom(name='R2',
              expression='8')

Point[134].uvw=['0',
                'R1',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['0',
                      'R2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['R2*sin(THETA)',
                      'R2*cos(THETA)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['R1*Sin(THETA)',
                      'R1*Cos(THETA)'],
                 nature=Nature['STANDARD'])

Point[135].uvw=['0',
                'R1+R2',
                '0']


Point[137].uvw=['(R1+R2)*Sin(THETA)',
                '(R1+R2)*Cos(THETA)',
                '0']


ParameterGeom['R2'].expression='3'


Point[136].uvw=['R1*Sin(THETA)',
                'R1*Cos(THETA)',
                '0']


saveProject()

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[136],
                            Point[134],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[137],
                            Point[135],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='R3',
              expression='1')

lastInstance = ParameterGeom(name='DELTA_1',
              expression='0.5*(THETA-R3/(R1+R2))')

lastInstance = ParameterGeom(name='DELTA_2',
              expression='DELTA_1+R3/(R1+R2)')

Point[135].coordSys=CoordSys['STATOR']


Point[137].coordSys=CoordSys['STATOR']


Point[134].coordSys=CoordSys['STATOR']


Point[136].coordSys=CoordSys['STATOR']


saveProject()

Point[8].coordSys=CoordSys['STATOR']


Point[9].coordSys=CoordSys['STATOR']


Point[12].coordSys=CoordSys['STATOR']


Point[11].coordSys=CoordSys['STATOR']


Point[10].coordSys=CoordSys['STATOR']


Point[13].coordSys=CoordSys['STATOR']


Point[14].coordSys=CoordSys['STATOR']


Point[15].coordSys=CoordSys['STATOR']


LineArcPivotPoint[158].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(R1+R2)*sin(delta_1)',
                      '(R1+R2)*cos(delta_1)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(R1+R2)*Sin(DELTA_2)',
                      '(R1+R2)*Cos(DELTA_2)'],
                 nature=Nature['STANDARD'])

ParameterGeom['R3'].expression='4'


lastInstance = ParameterGeom(name='R4',
              expression='1')

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[139],
                            Point[138],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(R1+R2+R4)*Sin(DELTA_2)',
                      '(R1+R2+R4)*Cos(DELTA_2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(R1+R2+R4)*Sin(DELTA_1)',
                      '(R1+R2+R4)*Cos(DELTA_1)'],
                 nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[140],
                            Point[141],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[137],
                            Point[139],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[138],
                            Point[135],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[138],
                      Point[141]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[139],
                      Point[140]],
            nature=Nature['STANDARD'])

Transf['ROTATION'].name='ROTATION_STATOR'


lastInstance = TransfRotation3AnglesPivotPoint(name='ROTATION_ROTOR',
                                coordSys=CoordSys['STATOR'],
                                pivotPoint=Point[5],
                                rotationAngles=RotationAngles(angleZ='ALPHA_DEG'))

lastInstance = ParameterGeom(name='THETA_DEG',
              expression='THETA*360/(2*Pi())')

Transf['ROTATION_ROTOR'].rotationAngles=RotationAngles(angleZ='THETA_DEG')


saveProject()

saveProject()

result = Line[159,162,158,163,157,161,160].propagate(transformation=Transf['ROTATION_ROTOR'],
          repetitionNumber=9)

saveProject()

saveProjectAs('MSAP_v1.21.FLU')

lastInstance = InfiniteBoxDisc(DISCOID=['2*(S1+S2+S3)',
                         '2*(S1+S2+S3)+2'])

saveProject()

buildFaces()

lastInstance = RegionFace(name='AIR',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue_Light'])

lastInstance = RegionFace(name='MAGNET_1',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_2',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

lastInstance = RegionFace(name='COIL_1',
           visibility=Visibility['VISIBLE'],
           color=Color['Green'])

lastInstance = RegionFace(name='COIL_2',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue'])

lastInstance = RegionFace(name='COIL_3',
           visibility=Visibility['VISIBLE'],
           color=Color['Red'])

lastInstance = RegionFace(name='STATOR',
           visibility=Visibility['VISIBLE'],
           color=Color['Grey_Aluminium'])

lastInstance = RegionFace(name='ROTOR',
           visibility=Visibility['VISIBLE'],
           color=Color['Grey_Anthracite'])

saveProject()

assignRegionToFaces(face=[Face[30],
                          Face[6]],
                    region=RegionFace['AIR'])

assignRegionToFaces(face=[Face[28]],
                    region=RegionFace['AIR'])

assignRegionToFaces(face=[Face[27],
                          Face[24],
                          Face[25],
                          Face[22],
                          Face[10],
                          Face[13],
                          Face[12],
                          Face[15]],
                    region=RegionFace['COIL_1'])

assignRegionToFaces(face=[Face[11],
                          Face[8],
                          Face[9],
                          Face[2],
                          Face[23],
                          Face[20],
                          Face[21],
                          Face[18]],
                    region=RegionFace['COIL_2'])

assignRegionToFaces(face=[Face[1],
                          Face[3],
                          Face[4],
                          Face[26],
                          Face[14],
                          Face[17],
                          Face[16],
                          Face[19]],
                    region=RegionFace['COIL_3'])

assignRegionToFaces(face=[Face[5]],
                    region=RegionFace['STATOR'])

assignRegionToFaces(face=[Face[29]],
                    region=RegionFace['ROTOR'])

assignRegionToFaces(face=[Face[31],
                          Face[39],
                          Face[37],
                          Face[35],
                          Face[33]],
                    region=RegionFace['MAGNET_1'])

assignRegionToFaces(face=[Face[32],
                          Face[40],
                          Face[38],
                          Face[36],
                          Face[34]],
                    region=RegionFace['AIR'])

saveProject()

RegionFace['COIL_2'].color=Color['Green']


RegionFace['COIL_1'].color=Color['Blue']


RegionFace['MAGNET_2'].color=Color['Green_Dark']


RegionFace['MAGNET_2'].color=Color['Pink']


FaceAutomatic[32,34,36,38,40].assignRegion(region=RegionFace['MAGNET_2'])

RegionFace['MAGNET_2'].color=Color['Magenta']


RegionFace['STATOR'].color=Color['Grey']


RegionFace['ROTOR'].color=Color['Grey']


saveProject()

saveProject()

ParameterGeom['R2'].expression='4'


ParameterGeom['R2'].expression='3.8'


saveProject()

ParameterGeom['R1'].expression='7'


ParameterGeom['R2'].expression='1.8'


saveProject()

ParameterGeom['S5'].expression='1'


