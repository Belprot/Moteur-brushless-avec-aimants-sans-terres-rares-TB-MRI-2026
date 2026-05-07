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

