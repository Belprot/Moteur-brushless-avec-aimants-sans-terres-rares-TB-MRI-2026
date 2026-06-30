#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1.FLU\persistent\Jython_log\Project_PyFlux_Log_1.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Fri May 08 09:21:54 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1.FLU')

lastInstance = MeshPoint(name='MAGNET',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='1',
          color=Color['Grey'])

lastInstance = MeshPoint(name='AIR_GAP',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='0.2',
          color=Color['Grey'])

lastInstance = MeshPoint(name='STATOR_IRON',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='4',
          color=Color['Grey'])

lastInstance = MeshPoint(name='ROTOR_IRON',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='4',
          color=Color['Grey'])

lastInstance = MeshPoint(name='AIR',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='10',
          color=Color['Grey'])

lastInstance = MeshPoint(name='INFINITE',
          lengthUnit=LengthUnit['MILLIMETER'],
          value='15',
          color=Color['Grey'])

lastInstance = InfiniteBoxDisc(DISCOID=['STAT_DIA',
                         'STAT_DIA*1.2'])

saveProject()

buildFaces()

Face[69].region=RegionFace['INFINITE']


PointCoordinates[244,241].mesh=MeshPoint['ROTOR_IRON']


Point[241,244,250,257,261,265,269,273,277,281].mesh=MeshPoint['ROTOR_IRON']


PointInfiniteBox[318,314,317,313,312,316,315,319].mesh=MeshPoint['INFINITE']


Point[62,44,43,32,31,22,1,10,214,196,195,177,176,158,157,139,138,120,119,101,100,82,81,63].mesh=MeshPoint['STATOR_IRON']


saveProject()

#! Mon May 11 09:08:31 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1.FLU')

ParameterGeom['R1'].expression='0.7'


saveProjectAs('MSAP_v2.1_B.FLU')

lastInstance = TransfRotation3AnglesPivotCoord(name='PROPAGATION_STATOR',
                                coordSys=CoordSys['STATOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='ALPHA_DEG'))

TransfRotation3AnglesPivotCoord['PROPAGATION_STAT'].delete()
TransfRotation3AnglesPivotCoord['PROPAGATION_STAT'].deleteForce()
LineSegment[7].delete()
Line[7].usedByWithName()
FaceAutomatic[ALL].delete()
LineSegment[7].delete()
LineSegment[8].delete()
lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      'ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['STATOR'],
                 uvw=['STAT_DIA/2-YOKE_THICK-TOOTH_LEN',
                      '-ALPHA_DEG/2'],
                 nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[24],
                      Point[6]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[23],
                      Point[6]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[25],
                      Point[7]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[7],
                      Point[21]],
            nature=Nature['STANDARD'])

Point[6].color=Color['Pink']


Point[7].color=Color['Pink']


lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[12],
                            Point[6]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[7],
                            Point[8]],
                  nature=Nature['STANDARD'])

saveProject()

buildFaces()

ParameterGeom['R1'].expression='0.9'


ParameterGeom['R1'].expression='0.8'


ParameterGeom['R1'].expression='0.75'


FaceAutomatic[ALL].delete()
lastInstance = TransfRotation3AnglesPivotCoord(name='PROPAGATION_ROTORX',
                                coordSys=CoordSys['ROTOR'],
                                pivotCoord=['0',
                                            '0'],
                                rotationAngles=RotationAngles(angleZ='BETA_DEG'))

TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].delete()
TransfRotation3AnglesPivotCoord['PROPAGATION_ROTOR'].deleteForce()
Transf['PROPAGATION_ROTORX'].name='PROPAGATION_ROTOR'


ParameterGeom['STAT_DIA'].name='EXT_STAT_DIA'


lastInstance = ParameterGeom(name='INT_STAT_DIA',
              expression='73')

Point[25].uvw=['INT_STAT_DIA/2',
               '-ALPHA_DEG/2',
               '0']


LineSegment[8].delete()
LineSegment[27].delete()
Point[6].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN',
              'ALPHA_DEG/2',
              '0']


Point[7].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN',
              '-ALPHA_DEG/2',
              '0']


Point[8].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_DIA/2-YOKE_THICK-TOOTH_LEN))+R2',
              '0']


Point[13].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_THICK/(EXT_STAT_DIA/2-YOKE_THICK-TOOTH_LEN))+R1',
               '0']


Point[14].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN+R1',
               'Asind(0.5*TOOTH_THICK/(EXT_STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1))',
               '0']


Point[15].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN+R1',
               '-Asind(0.5*TOOTH_THICK/(EXT_STAT_DIA/2-YOKE_THICK-TOOTH_LEN+R1))',
               '0']


Point[9].uvw=['INT_STAT_DIA/2+TOOTH_TIP_LEN-R1',
              '-Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_DIA/2-YOKE_THICK-TOOTH_LEN-R1))',
              '0']


LineArcPivotCoord[18].delete()
LineArcPivotCoord[15].delete()
ParameterGeom['EXT_STAT_DIA'].name='EXT_STAT_D'


ParameterGeom['INT_STAT_DIA'].name='INT_STAT_D'


Point[5].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN+R1',
              'Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1))',
              '0']


Point[5].uvw=['INT_STAT_D/2+R1',
              'Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1))',
              '0']


Point[19].uvw=['INT_STAT_D/2+R1',
               '-Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN+R1))',
               '0']


Point[5].uvw=['INT_STAT_D/2+R1',
              'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+R1))',
              '0']


Point[19].uvw=['INT_STAT_D/2+R1',
               '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+R1))',
               '0']


Point[3].uvw=['INT_STAT_D',
              'Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R2',
              '0']


Point[3].uvw=['INT_STAT_D/2',
              'Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))-R2',
              '0']


Point[17].uvw=['INT_STAT_D/2',
               '-Asind(0.5*TOOTH_TIP_THICK/(EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-TOOTH_TIP_LEN))+R2',
               '0']


Point[17].uvw=['INT_STAT_D/2',
               '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2))+R2',
               '0']


Point[3].uvw=['INT_STAT_D/2',
              'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2))+R2',
              '0']


Point[3].uvw=['INT_STAT_D/2',
              'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2))-R2',
              '0']


Point[24].uvw=['INT_STAT_D/2',
               'ALPHA_DEG/2',
               '0']


ParameterGeom['TOOTH_LEN'].delete()
ParameterGeom['TOOTH_LEN'].usedByWithName()
Point[13].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN))+R1',
               '0']


Point[12].uvw=['EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN))-R2',
               '0']


Point[16].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               '-Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN))-R2',
               '0']


Point[8].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN))+R2',
              '0']


ParameterGeom['TOOTH_LEN'].usedByWithName()
Point[9].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN-R1',
              '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R1))',
              '0']


Point[11].uvw=['EXT_STAT_D/2-YOKE_THICK-TOOTH_LEN-R1',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R1))',
               '0']


saveProject()

ParameterGeom['TOOTH_LEN'].usedByWithName()
Point[11].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN-R1',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R1))',
               '0']


saveProject()

saveProject()

ParameterGeom['TOOTH_LEN'].usedByWithName()
Point[12].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN))-R2',
               '0']


saveProject()

ParameterGeom['TOOTH_LEN'].usedByWithName()
Point[14].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN+R1',
               'Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN+R1))',
               '0']


Point[15].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN+R1',
               '-Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN+R1))',
               '0']


saveProject()

saveProject()

ParameterGeom['TOOTH_LEN'].usedByWithName()
ParameterGeom['TOOTH_LEN'].delete()
saveProject()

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
                  defPoint=[Point[17],
                            Point[3]],
                  nature=Nature['STANDARD'])

saveProject()

saveProject()

ParameterGeom['YOKE_THICK'].expression='6'


ParameterGeom['TOOTH_THICK'].expression='7'


saveProject()

PointCoordinates[249].delete()
saveProject()

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[6],
                      Point[23]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[7],
                      Point[21]],
            nature=Nature['STANDARD'])

saveProject()

saveProject()

