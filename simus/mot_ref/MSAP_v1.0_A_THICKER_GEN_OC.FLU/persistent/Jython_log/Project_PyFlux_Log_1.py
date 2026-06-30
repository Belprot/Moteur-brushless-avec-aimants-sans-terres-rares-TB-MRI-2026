#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1.FLU\persistent\Jython_log\Project_PyFlux_Log_0.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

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

