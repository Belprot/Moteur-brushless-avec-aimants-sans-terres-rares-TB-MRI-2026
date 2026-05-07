#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.0.FLU')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STATOR_DIA/2-YOKE_THICK-TOOTH_LENGTH-TOOTH_TIP_THICK',
                      'Asind(0.5*TOOTH_THICK/(STATOR_DIA/2-YOKE_THICK-TOOTH_LENGTH-TOOTH_TIP_THICK))'],
                 nature=Nature['STANDARD'])

ParameterGeom['TOOTH_TIP_LENGTH'].name='TOOTH_TIP_LENGTH_'


ParameterGeom['TOOTH_TIP_THICK'].name='TOOTH_TIP_LENGTH'


ParameterGeom['TOOTH_TIP_LENGTH_'].name='TOOTH_TIP_THICK'


ParameterGeom['TOOTH_TIP_LENGTH'].name='TOOTH_TIP_LEN'


ParameterGeom['TOOTH_LENGTH'].name='TOOTH_LEN'


ParameterGeom['STATOR_DIA'].name='STAT_DIA'


Point[6].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = ParameterGeom(name='R',
              expression='1')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-1',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-0.5',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

PointCoordinates[10].delete()
PointCoordinates[11].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-0.5',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

Point[10].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+0.2',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))',
               '0']


Point[10].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))',
               '0']


PointCoordinates[10].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-0.5',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-0.5',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-0.5))'],
                 nature=Nature['STANDARD'])

PointCoordinates[10].delete()
Point[11].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R))',
               '0']


ParameterGeom['R'].expression='0.3'


Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R))',
              '0']


Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))',
              '0']


saveProject()

saveProject()

Point[11].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R-1',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R))',
               '0']


Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-5',
              '0']


Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-1',
              '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[6],
                      Point[11]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[3],
                            Point[8]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcRadius(color=Color['Grey'],
              visibility=Visibility['VISIBLE'],
              coordSys=CoordSys['STATOR'],
              radius='3',
              defPoint=[Point[8],
                        Point[11]],
              nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[3],
                      Point[2]],
            nature=Nature['STANDARD'])

Line[3].radius='2'


Line[3].radius='1'


Line[3].radius='1.5'


Point[11].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R))',
               '0']


ParameterGeom['R'].expression='1'


Line[3].radius='1'


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[7],
                            Point[6]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[5],
                      Point[4]],
            nature=Nature['STANDARD'])

ParameterGeom['TOOTH_THICK'].expression='4'


ParameterGeom['TOOTH_TIP_THICK'].expression='12'


ParameterGeom['TOOTH_TIP_LEN'].expression='3'


ParameterGeom['TOOTH_LEN'].expression='8'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2',
                      '180'],
                 nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[1],
                            Point[10]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[10],
                            Point[1]],
                  nature=Nature['STANDARD'])

LineArcRadius[3].delete()
Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R))'],
                 nature=Nature['STANDARD'])

Point[12].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-R',
               '0']


PointCoordinates[8].delete()
LineArcPivotCoord[2].delete()
PointCoordinates[8].delete()
Point[9].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R',
              '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))',
              '0']


Point[9].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R',
              '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R))',
              '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-R'],
                 nature=Nature['STANDARD'])

Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))+R',
              '0']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[12],
                            Point[3]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[3],
                            Point[12]],
                  nature=Nature['STANDARD'])

LineArcPivotCoord[2].delete()
LineArcPivotCoord[3].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[3],
                            Point[12]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[8],
                            Point[5]],
                  nature=Nature['STANDARD'])

ParameterGeom['R'].expression='0.5'


lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='1',
             defPoint=[Point[12],
                       Point[11]],
             nature=Nature['STANDARD'])

Line[9].angle='90'


Line[9].angle='80'


Line[9].angle='75'


saveProject()

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='75',
             defPoint=[Point[9],
                       Point[8]],
             nature=Nature['STANDARD'])

saveProject()

LineArcPivotCoord[2].delete()
LineSegment[4].delete()
LineSegment[6].delete()
LineArcPivotCoord[3].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))+R'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R',
                      'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R',
                      '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-R'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[13],
                            Point[12]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[8],
                            Point[16]],
                  nature=Nature['STANDARD'])

PointCoordinates[5].delete()
PointCoordinates[3].delete()
lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='75',
             defPoint=[Point[13],
                       Point[14]],
             nature=Nature['STANDARD'])

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='75',
             defPoint=[Point[16],
                       Point[15]],
             nature=Nature['STANDARD'])

Line[4].angle='90'


Line[4].angle='105'


Line[4].angle='100'


Line[4].angle='90'


startMacroTransaction()
Line[6].angle='90'

Line[6].defPoint=[Point[15],
                  Point[16]]

endMacroTransaction()

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R))'],
                 nature=Nature['STANDARD'])

PointCoordinates[3].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R))-R'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R'],
                 nature=Nature['STANDARD'])

result = PointCoordinates[6].computePointDistance(point=[Point[17]])

result = PointCoordinates[6].computePointDistance(point=[Point[3]])

PointCoordinates[17].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['XY1'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))+R'],
                 nature=Nature['STANDARD'])

Point[17].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
               '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R',
               '0']


PointCoordinates[17].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R'],
                 nature=Nature['STANDARD'])

Point[17].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
               '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))+R',
               '0']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[17],
                      Point[7]],
            nature=Nature['STANDARD'])

LineArcPivotCoord[5].delete()
result = LineSegment[11].computeLengthLines()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[3],
                      Point[6]],
            nature=Nature['STANDARD'])

result = LineSegment[5].computeLengthLines()

LineSegment[5].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[3],
                            Point[6]],
                  nature=Nature['STANDARD'])

result = LineArcPivotCoord[5].computeLengthLines()

result = PointCoordinates[5].computePointDistance(point=[Point[6]])

ParameterGeom['R'].expression='0.7'


ParameterGeom['R'].expression='1'


lastInstance = ParameterGeom(name='R1',
              expression='0.5')

lastInstance = ParameterGeom(name='R2',
              expression='R1*1.2')

ParameterGeom['R1'].delete()
ParameterGeom['R2'].delete()
ParameterGeom['R1'].name='R2'


ParameterGeom['R'].name='R1'


ParameterGeom['R2'].expression='R1*1.2'


Point[3].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
              'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R2',
              '0']


Point[17].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
               '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))+R2',
               '0']


Point[12].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-R2',
               '0']


Line[9].angle='100'


Line[9].angle='95'


Line[6].angle='95'


Point[16].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
               '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))-R2',
               '0']


ParameterGeom['R1'].expression='0.5'


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN-R1',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1))'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1',
                      '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1))'],
                 nature=Nature['STANDARD'])

PointCoordinates[18].delete()
LineSegment[11].delete()
LineArcPivotCoord[5].delete()
LineSegment[1].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[19],
                      Point[9]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[11],
                      Point[5]],
            nature=Nature['STANDARD'])

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[17],
                       Point[19]],
             nature=Nature['STANDARD'])

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[3],
                       Point[5]],
             nature=Nature['STANDARD'])

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[5],
                       Point[3]],
             nature=Nature['STANDARD'])

LineArcAngle[12].delete()
result = LineArcAngle[13].computeLengthLines()

result = LineArcAngle[11].computeLengthLines()

result = LineArcAngle[10].computeLengthLines()

result = LineArcAngle[9].computeLengthLines()

result = LineArcAngle[10].computeLengthLines()

Point[8].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN))+R2',
              '0']


Line[10].angle='95'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[14],
                      Point[2]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[4],
                      Point[15]],
            nature=Nature['STANDARD'])

saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[17],
                            Point[3]],
                  nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK+R1',
                      'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK))'],
                 nature=Nature['STANDARD'])

Point[18].uvw=['STAT_DIA/2-YOKE_THICK-R1',
               'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK))',
               '0']


Point[18].uvw=['STAT_DIA/2-YOKE_THICK-R1',
               'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-R1))',
               '0']


Point[14].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1',
               'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1))',
               '0']


Point[15].uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1',
               '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1))',
               '0']


Point[4].coordSys=CoordSys['STATOR']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-R1',
                      '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK+R1))'],
                 nature=Nature['STANDARD'])

Point[20].uvw=['STAT_DIA/2-YOKE_THICK-R1',
               '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK-R1))',
               '0']


saveProject()

Point[2].uvw=['STAT_DIA/2-YOKE_THICK',
              'Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK))+R2',
              '0']


LineSegment[12].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[14],
                      Point[18]],
            nature=Nature['STANDARD'])

LineSegment[14].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[15],
                      Point[20]],
            nature=Nature['STANDARD'])

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[18],
                       Point[2]],
             nature=Nature['STANDARD'])

Point[4].uvw=['STAT_DIA/2-YOKE_THICK',
              '-Asind(0.5*TOOTH_THICK/(STAT_DIA/2-YOKE_THICK))-R2',
              '0']


lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[4],
                       Point[20]],
             nature=Nature['STANDARD'])

LineArcPivotCoord[7].delete()
LineArcPivotCoord[8].delete()
PointCoordinates[10].delete()
saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2',
                      'ALPHA'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2',
                      'ALPHA_DEG'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2',
                      'ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[21].delete()
PointCoordinates[10].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2',
                      '-ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK',
                      '-ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK',
                      'ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      'ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN',
                      '-ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[24],
                      Point[23]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[25],
                      Point[21]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[3],
                            Point[24]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[25],
                            Point[17]],
                  nature=Nature['STANDARD'])

PointCoordinates[7].delete()
PointCoordinates[6].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[2],
                            Point[23]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[21],
                            Point[4]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[10],
                            Point[1]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[1],
                            Point[22]],
                  nature=Nature['STANDARD'])

saveProject()

ParameterGeom['TOOTH_THICK'].expression='5'


ParameterGeom['TOOTH_TIP_THICK'].expression='12.5'


ParameterGeom['TOOTH_THICK'].expression='6'


ParameterGeom['TOOTH_THICK'].expression='7'


ParameterGeom['TOOTH_THICK'].expression='6'


ParameterGeom['TOOTH_LEN'].expression='10'


ParameterGeom['TOOTH_LEN'].expression='40'


ParameterGeom['TOOTH_LEN'].expression='20'


ParameterGeom['TOOTH_LEN'].expression='18'


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[23],
                      Point[22]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[21],
                      Point[10]],
            nature=Nature['STANDARD'])

saveProject()

saveProject()

Point[ALL].color=Color['Pink']


PointCoordinates[1].delete()
lastInstance = TransfRotation3AnglesPivotCoord(name='PROPAGATION',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='ALPHA_DEG'))

Transf['PROPAGATION'].name='PROPAGATION_STAT'


buildFaces()

result = FaceAutomatic[ALL].propagate(transformation=Transf['PROPAGATION_STAT'],
          repetitionNumber=11,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

saveProject()

lastInstance = ParameterGeom(name='BETA',
              expression='Pi()/5')

lastInstance = ParameterGeom(name='BETA_DEG',
              expression='BETA*180/Pi()')

lastInstance = ParameterGeom(name='rotor_dia',
              expression='69')

lastInstance = ParameterGeom(name='mangnet_thick',
              expression='3')

lastInstance = ParameterGeom(name='MANGNET_angle',
              expression='30')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[241].delete()
saveProject()

lastInstance = ParameterGeom(name='rotor_core_len',
              expression='5')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA-ROTOR_CORE_LEN',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_CORE_LEN',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[241].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2-ROTOR_CORE_LEN',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      'MANGNET_ANGLE/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2',
                      '-MANGNET_ANGLE/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+1',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

result = PointCoordinates[24].computePointDistance(point=[Point[22]])

result = checkGeometry()

saveProjectAs('MSAP_v2.1.FLU')

ParameterGeom['ROTOR_DIA'].expression='65'


Point[247].uvw=['ROTOR_DIA/2+MANGNET_THICK',
                'BETA_DEG/2',
                '0']


Point[247].uvw=['ROTOR_DIA/2+MANGNET_THICK',
                'MANGNET_ANGLE',
                '0']


Point[247].uvw=['ROTOR_DIA/2+MANGNET_THICK',
                'MANGNET_ANGLE/2',
                '0']


lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+MANGNET_THICK',
                      '-MANGNET_ANGLE/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+MANGNET_THICK/2',
                      '0'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[244],
                      Point[242]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[243],
                      Point[241]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[245],
                      Point[247]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[248]],
            nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[245],
                            Point[246]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[246],
                            Point[245]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[248],
                            Point[247]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[241],
                            Point[244]],
                  nature=Nature['STANDARD'])

LineArcPivotCoord[281].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[245],
                            Point[242]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[243],
                            Point[246]],
                  nature=Nature['STANDARD'])

PointCoordinates[244,242,245,247,246,248,243,241,249].color=Color['Pink_Dark']


buildFaces()

lastInstance = TransfRotation3AnglesPivotCoord(name='PROPAGATION_ROTOR',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

result = FaceAutomatic[38,39].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

saveProject()

lastInstance = RegionFace(name='STATOR_IRON',
           visibility=Visibility['VISIBLE'],
           color=Color['Grey'])

lastInstance = RegionFace(name='ROTOR_IRON',
           visibility=Visibility['VISIBLE'])

lastInstance = RegionFace(name='PH1_P',
           visibility=Visibility['VISIBLE'])

lastInstance = RegionFace(name='PH1_M',
           visibility=Visibility['VISIBLE'],
           color=Color['Green'])

lastInstance = RegionFace(name='PH2_M',
           visibility=Visibility['VISIBLE'])

lastInstance = RegionFace(name='PH2_P',
           visibility=Visibility['VISIBLE'],
           color=Color['Red'])

RegionFace['PH1_P'].color=Color['Green']


RegionFace['PH2_M'].color=Color['Red']


lastInstance = RegionFace(name='PH3_M',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue'])

lastInstance = RegionFace(name='PH3_P',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue'])

RegionFace['PH1_M'].color=Color['Red']


RegionFace['PH1_P'].color=Color['Red']


RegionFace['PH1_M'].name='PH_A_M'


RegionFace['PH1_P'].name='PH_A_P'


startMacroTransaction()
RegionFace['PH2_P'].color=Color['Green']

RegionFace['PH2_P'].name='PH_B_P'

endMacroTransaction()

startMacroTransaction()
RegionFace['PH2_M'].color=Color['Green']

RegionFace['PH2_M'].name='PH_B_M'

endMacroTransaction()

RegionFace['PH3_M'].name='PH_C_M'


RegionFace['PH3_P'].name='PH_C_P'


FaceAutomatic[28,16].region=RegionFace['PH_A_M']


FaceAutomatic[28,16].region=RegionFace['PH_B_M']


FaceAutomatic[17,27,22,34].region=RegionFace['PH_B_P']


FaceAutomatic[33,23].region=RegionFace['PH_B_M']


FaceAutomatic[26,2,31,21].region=RegionFace['PH_A_P']


FaceAutomatic[15,3,20,32].region=RegionFace['PH_A_P']


FaceAutomatic[15,3,20,32].region=RegionFace['PH_A_M']


FaceAutomatic[19,29,24,36].region=RegionFace['PH_C_M']


FaceAutomatic[30,18,35,25].region=RegionFace['PH_C_P']


saveProject()

saveProject()

TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].delete()
buildFaces()

FaceAutomatic[38,40,41,42,43,44,45,47,48,46].region=RegionFace['ROTOR_IRON']


RegionFace['ROTOR_IRON'].color=Color['Grey']


FaceAutomatic[6,7,8,9,10,11,12,13,14,1,4,5].region=RegionFace['STATOR_IRON']


saveProject()

lastInstance = RegionFace(name='MAGNET_1',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_2',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

lastInstance = RegionFace(name='MAGNET_3',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_4',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

lastInstance = RegionFace(name='MAGNET_5',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_6',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

lastInstance = RegionFace(name='MAGNET_7',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_8',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

lastInstance = RegionFace(name='MAGNET_9',
           visibility=Visibility['VISIBLE'],
           color=Color['Yellow'])

lastInstance = RegionFace(name='MAGNET_10',
           visibility=Visibility['VISIBLE'],
           color=Color['Magenta'])

saveProject()

Face[50].region=RegionFace['MAGNET_1']


Face[49].region=RegionFace['MAGNET_2']


Face[39].region=RegionFace['MAGNET_3']


Face[57].region=RegionFace['MAGNET_4']


Face[56].region=RegionFace['MAGNET_5']


Face[55].region=RegionFace['MAGNET_6']


Face[54].region=RegionFace['MAGNET_7']


Face[53].region=RegionFace['MAGNET_7']


Face[53].region=RegionFace['MAGNET_8']


Face[52].region=RegionFace['MAGNET_9']


Face[51].region=RegionFace['MAGNET_10']


saveProject()

lastInstance = CoordSysCylindrical(name='MAGNET_1',
                    parentCoordSys=Local(coordSys=CoordSys['XY1']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '0*BETA_DEG/2'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_2',
                    parentCoordSys=Local(coordSys=CoordSys['XY1']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-1*BETA_DEG/2'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

CoordSys['MAGNET_2'].parentCoordSys=Local(coordSys=CoordSys['ROTOR'])


CoordSys['MAGNET_2'].origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                             '-1*BETA_DEG',
                             '0']


CoordSys['MAGNET_2'].origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                             '-2*BETA_DEG',
                             '0']


CoordSys['MAGNET_2'].origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                             '-1*BETA_DEG',
                             '0']


lastInstance = CoordSysCylindrical(name='MAGNET_3',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-2*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

CoordSys['MAGNET_1'].parentCoordSys=Local(coordSys=CoordSys['ROTOR'])


Face[39].region=RegionFace['MAGNET_1']


Face[39].region=RegionFace['MAGNET_2']


startMacroTransaction()
Face[39].color=Color['Yellow']

Face[39].region=RegionFace['MAGNET_7']

endMacroTransaction()

Face[39].region=RegionFace['MAGNET_10']


startMacroTransaction()
Face[39].color=Color['Yellow']

Face[39].region=RegionFace['MAGNET_9']

endMacroTransaction()

Face[39].region=RegionFace['MAGNET_1']


Face[39].region=RegionFace['MAGNET_2']


startMacroTransaction()
Face[39].color=Color['Yellow']

Face[39].region=RegionFace['MAGNET_3']

endMacroTransaction()

Face[39].region=RegionFace['MAGNET_4']


startMacroTransaction()
Face[39].color=Color['Yellow']

Face[39].region=RegionFace['MAGNET_1']

endMacroTransaction()

Face[57].region=RegionFace['MAGNET_2']


Face[56].region=RegionFace['MAGNET_3']


Face[55].region=RegionFace['MAGNET_4']


Face[54].region=RegionFace['MAGNET_5']


Face[53].region=RegionFace['MAGNET_6']


Face[52].region=RegionFace['MAGNET_7']


Face[51].region=RegionFace['MAGNET_7']


Face[51].color=Color['Magenta']


Face[49].region=RegionFace['MAGNET_10']


Face[50].region=RegionFace['MAGNET_9']


Face[51].region=RegionFace['MAGNET_8']


RegionFace['MAGNET_7'].color=Color['Yellow']


lastInstance = CoordSysCylindrical(name='MAGNET_4',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '3*BETA_DEG/2'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

CoordSysCylindrical['MAGNET_4'].delete()
lastInstance = CoordSysCylindrical(name='MAGNET_4',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-3*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_5',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-4*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_6',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-5*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_7',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-6*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_8',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-7*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_9',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-8*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

lastInstance = CoordSysCylindrical(name='MAGNET_10',
                    parentCoordSys=Local(coordSys=CoordSys['ROTOR']),
                    origin=['ROTOR_DIA/2+MANGNET_THICK/2',
                            '-9*BETA_DEG'],
                    rotationAngles=RotationAngles(angleZ='0'),
                    visibility=Visibility['VISIBLE'])

saveProject()

saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+MANGNET_THICK+0.5',
                      'BETA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['ROTOR_DIA/2+MANGNET_THICK+0.5',
                      '-BETA_DEG/2'],
                 nature=Nature['STANDARD'])

PointCoordinates[302,303].color=Color['Pink_Dark']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[303],
                            Point[302]],
                  nature=Nature['STANDARD'])

FaceAutomatic[58].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[242],
                      Point[302]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[243],
                      Point[303]],
            nature=Nature['STANDARD'])

saveProject()

result = checkGeometry()

buildFaces()

result = checkGeometry()

result = checkGeometry()

FaceAutomatic[37].delete()
result = FaceAutomatic[58].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

result = checkGeometry()

buildFaces()

result = checkGeometry()

saveProject()

lastInstance = RegionFace(name='MOBILE_AIR',
           visibility=Visibility['VISIBLE'],
           color=Color['Orange'])

lastInstance = RegionFace(name='STATIC_AIR',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue_Light'])

FaceAutomatic[61,60,37,58,67,66,65,64,63,62].region=RegionFace['MOBILE_AIR']


Face[68].region=RegionFace['STATIC_AIR']


saveProject()

closeProject()

exit()
