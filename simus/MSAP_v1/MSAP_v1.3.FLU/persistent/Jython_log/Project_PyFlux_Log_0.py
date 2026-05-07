#! Flux2D 25.0
newProject()

GeomMeshOptions[1].meshRelativeEpsilon=1.00000e-05

AidedMesh[1].aidedMeshState=AidedMeshInactivated()

SketcherOption[1].magnetizationGrid=MagnetizationGrid(gridActivation='OUI',lengthGridCell=10.0,cellSubdivision=10,subdivisionPoint=10)

saveProjectAs('MSAP_v1.FLU')

lastInstance = CoordSysCartesian(name='Stator',
                  parentCoordSys=Local(coordSys=CoordSys['XY1']),
                  origin=['0',
                          '0'],
                  rotationAngles=RotationAngles(angleZ='0'),
                  visibility=Visibility['VISIBLE'])

CoordSys['STATOR'].parentCoordSys=GlobalUnits(lengthUnit=LengthUnit['MILLIMETER'],
                                              angleUnit=AngleUnit['DEGREE'])


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['10',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['15',
                      '0'],
                 nature=Nature['STANDARD'])

Point[1].uvw=['0',
              '10',
              '0']


Point[2].uvw=['0',
              '15',
              '0']


saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['Cos(Pi()/6)',
                      'Sin(Pi()/6)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['10*Cos(Pi()/6)',
                      '10*Sin(Pi()/6)'],
                 nature=Nature['STANDARD'])

Point[3].uvw=['15*Cos(Pi()/6)',
              'Sin(Pi()/6)',
              '0']


Point[3].uvw=['15*Cos(Pi()/6)',
              '15*Sin(Pi()/6)',
              '0']


saveProject()

#! Mon May 04 20:41:50 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.FLU')

lastInstance = ParameterGeom(name='S1',
              expression='10')

lastInstance = ParameterGeom(name='S2',
              expression='15')

Point[1].uvw=['0',
              'S1',
              '0']


Point[2].uvw=['0',
              'S2',
              '0']


Point[3].uvw=['S2*Cos(Pi()/6)',
              'S2*Sin(Pi()/6)',
              '0']


Point[4].uvw=['S1*Cos(Pi()/6)',
              'S1*Sin(Pi()/6)',
              '0']


saveProject()

ParameterGeom['S1'].expression='5'


ParameterGeom['S1'].expression='10'


Point[3].uvw=['S2*Cos(Pi()/12)',
              'S2*Sin(Pi()/12)',
              '0']


Point[4].uvw=['S1*Cos(Pi()/3)',
              'S1*Sin(Pi()/3)',
              '0']


Point[3].uvw=['S2*Cos(Pi()/3)',
              'S2*Sin(Pi()/3)',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['0',
                      '0'],
                 nature=Nature['STANDARD'])

Point[2].uvw=['0',
              'S1+S2',
              '0']


Point[3].uvw=['(S1+S2)*Cos(Pi()/3)',
              '(S1+S2)*Sin(Pi()/3)',
              '0']


ParameterGeom['S2'].expression='5'


lastInstance = ParameterGeom(name='S3',
              expression='1')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(S1+S2+S3)*Cos(Pi()/3)',
                      '(S1+S2+S3)*Sin(Pi()/3)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['(S1+S2+S3)',
                      '(S1+S2+S3)'],
                 nature=Nature['STANDARD'])

Point[7].uvw=['(S1+S2+S3)',
              '0',
              '0']


Point[7].uvw=['0',
              'S1+S2+S3',
              '0']


lastInstance = ParameterGeom(name='alpha',
              expression='Pi()/12')

Point[4].uvw=['S1*Cos(alpha)',
              'S1*Sin(alpha)',
              '0']


Point[4].uvw=['S1*Cos(ALPHA)',
              'S1*Cos(Alpha)',
              '0']


Point[4].uvw=['S1*sin(ALPHA)',
              'S1*Cos(Alpha)',
              '0']


ParameterGeom['ALPHA'].expression='Pi()/6'


Point[3].uvw=['(S1+S2)*sin(alpha)',
              '(S1+S2)*cos(alpha)',
              '0']


Point[6].uvw=['(S1+S2+S3)*sin(alpha)',
              '(S1+S2+S3)*cos(alpha)',
              '0']


lastInstance = TransfRotation3AnglesPivotCoord(name='Transf_1',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['S1',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='ALPHA'))

TransfRotation3AnglesPivotCoord['TRANSF_1'].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['1',
                      '10'],
                 nature=Nature['STANDARD'])

lastInstance = ParameterGeom(name='S4',
              expression='2')

lastInstance = ParameterGeom(name='BETA_1',
              expression='0.5*(ALPHA-S4/S1)')

lastInstance = ParameterGeom(name='BETA_2',
              expression='BETA_1+S4/S1')

Point[8].uvw=['S1*Sin(BETA_1)',
              'S1*cos(BETA_1)',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['S1*Sin(BETA_2)',
                      'S1*Cos(BETA_2)'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = ParameterGeom(name='S5',
              expression='2')

lastInstance = ParameterGeom(name='S6',
              expression='2')

lastInstance = ParameterGeom(name='GAMMA_1',
              expression='alpha-S6/(S1+S5)')

ParameterGeom['GAMMA_1'].expression='0.5*(ALPHA-S6/(S1+S5))'


lastInstance = ParameterGeom(name='GAMMA_2',
              expression='GAMMA_1+S6/(S1+S5)')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S5)*Sin(GAMMA_1)',
                      '(S1+S5)*Cos(GAMMA_1)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S5)*Sin(GAMMA_2)',
                      '(S1+S5)*Cos(GAMMA_2)'],
                 nature=Nature['STANDARD'])

ParameterGeom['S6'].expression='1'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S5)*Sin(BETA_2)',
                      '(S1+S5)*Cos(BETA_2)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S5)*Sin(BETA_1)',
                      '(S1+S5)*Cos(BETA_1)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S2)*Sin(GAMMA_1)',
                      '(S1+S2)*Cos(BETA_1)'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['(S1+S2)*Sin(GAMMA_2)',
                      '(S1+S2)*Cos(BETA_2)'],
                 nature=Nature['STANDARD'])

Point[14].uvw=['(S1+S2)*Sin(GAMMA_1)',
               '(S1+S2)*Cos(GAMMA_1)',
               '0']


Point[15].uvw=['(S1+S2)*Sin(GAMMA_2)',
               '(S1+S2)*Cos(GAMMA_2)',
               '0']


saveProject()

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[2],
                      Point[1]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[4],
                      Point[3]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['XY1'],
                  defPoint=[Point[7],
                            Point[6],
                            Point[5]],
                  nature=Nature['STANDARD'])

startMacroTransaction()
Line[3].coordSys=CoordSys['STATOR']

Line[3].defPoint=[Point[6],
                  Point[7],
                  Point[5]]

endMacroTransaction()

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[4],
                            Point[9],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[8],
                            Point[1],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[12],
                            Point[11],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[10],
                            Point[13],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[3],
                            Point[15],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotPoint(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  defPoint=[Point[14],
                            Point[2],
                            Point[5]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[10],
                      Point[14]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[11],
                      Point[15]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[9],
                      Point[12]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[8],
                      Point[13]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[3],
                      Point[6]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[2],
                      Point[7]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = SymmetryYaxis(physicalType=SymmetryNotDefined(),
              position='0')

lastInstance = TransfRotation3AnglesPivotPoint(name='Transf_1',
                                coordSys=CoordSys['STATOR'],
                                pivotPoint=Point[5],
                                rotationAngles=RotationAngles(angleZ='ALPHA'))

Transf['TRANSF_1'].name='ROTATION'


Transf['ROTATION'].rotationAngles=RotationAngles(angleZ='ALPHA*360')


result = LineSegment[1].propagate(transformation=Transf['ROTATION'],
          repetitionNumber=1)

Transf['ROTATION'].rotationAngles=RotationAngles(angleZ='ALPHA')


Transf['ROTATION'].rotationAngles=RotationAngles(angleZ='360/12')


lastInstance = ParameterGeom(name='ALPHA_DEG',
              expression='ALPHA*(360/2*Pi())')

Transf['ROTATION'].rotationAngles=RotationAngles(angleZ='ALPHA_DEG')


LinePropagated[16].delete()
PointPropagated[17].delete()
PointPropagated[16].delete()
saveProject()

