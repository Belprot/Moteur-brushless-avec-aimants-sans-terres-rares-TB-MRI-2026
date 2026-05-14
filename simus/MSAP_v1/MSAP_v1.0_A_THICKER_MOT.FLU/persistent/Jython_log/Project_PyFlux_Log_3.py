#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1_C.FLU\persistent\Jython_log\Project_PyFlux_Log_2.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('MSAP_v2.1_C.FLU')

buildFaces()

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
buildFaces()

lastInstance = InfiniteBoxDisc(DISCOID=['EXT_STAT_D',
                         'EXT_STAT_D*1.3'])

saveProject()

result = checkGeometry()

LineArcPivotCoord[29].delete()
LineArcPivotCoord[29].delete()
LineArcPivotCoord[29].deleteForce()
LineArcPivotCoord[28].deleteForce()
result = checkGeometry()

LineSegment[18].delete()
LineSegment[12].delete()
LineSegment[14].delete()
LineSegment[27].delete()
LineSegment[7].delete()
LineSegment[26].delete()
result = checkGeometry()

result = checkGeometry()

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
saveProject()

deleteMesh()

saveProject()

cleanAllMeshInformation()

saveProject()

Point[6].usedByWithName()
Point[1].usedByWithName()
Point[2].usedByWithName()
Point[3].usedByWithName()
Point[4].usedByWithName()
Point[5].usedByWithName()
Point[7].usedByWithName()
Point[8].usedByWithName()
Point[9].usedByWithName()
Point[10].usedByWithName()
Point[11].usedByWithName()
Point[12].usedByWithName()
Point[13].usedByWithName()
Point[14].usedByWithName()
Point[15].usedByWithName()
Point[16].usedByWithName()
Point[17].usedByWithName()
Point[18].usedByWithName()
Point[19].usedByWithName()
Point[20].usedByWithName()
Point[21].usedByWithName()
Point[22].usedByWithName()
Point[23].usedByWithName()
Point[24].usedByWithName()
Point[25].usedByWithName()
Point[241].usedByWithName()
Point[242].usedByWithName()
Point[243].usedByWithName()
Point[244].usedByWithName()
Point[245].usedByWithName()
Point[246].usedByWithName()
Point[247].usedByWithName()
Point[248].usedByWithName()
Point[302].usedByWithName()
Point[303].usedByWithName()
Line[ALL].delete()
saveProject()

FaceAutomatic[ALL].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[24],
                      Point[6]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[6],
                      Point[23]],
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

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[25],
                            Point[17]],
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
                  defPoint=[Point[7],
                            Point[8]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[12],
                            Point[6]],
                  nature=Nature['STANDARD'])

buildFaces()

buildFaces()

result = checkGeometry()

FaceAutomatic[ALL].delete()
LineArcAngle[10].delete()
LineArcPivotCoord[28].delete()
LineArcPivotCoord[29].delete()
LineArcAngle[9].delete()
saveProject()

lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='R1',
             defPoint=[Point[12],
                       Point[11]],
             nature=Nature['STANDARD'])

LineArcAngle[9].delete()
lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[12],
                       Point[11]],
             nature=Nature['STANDARD'])

Line[9].angle='88'


Line[9].angle='85'


Line[9].angle='80'


Line[9].angle='90'


Point[12].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R2))-R2',
               '0']


Point[12].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN+R2))-R2',
               '0']


Point[8].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R2))+R2',
              '0']


lastInstance = LineArcAngle(color=Color['Grey'],
             visibility=Visibility['VISIBLE'],
             coordSys=CoordSys['STATOR'],
             angle='90',
             defPoint=[Point[9],
                       Point[8]],
             nature=Nature['STANDARD'])

Point[8].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
              '-Asind(0.5*TOOTH_TIP_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN+R2))+R2',
              '0']


Point[16].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               '-Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R2))-R2',
               '0']


Point[13].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R2))+R2',
               '0']


Point[13].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN+R2))+R2',
               '0']


Point[13].uvw=['INT_STAT_D/2+TOOTH_TIP_LEN',
               'Asind(0.5*TOOTH_THICK/(INT_STAT_D/2+TOOTH_TIP_LEN-R2))+R2',
               '0']


saveProject()

saveProject()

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

LineArcPivotCoord[28].delete()
LineArcPivotCoord[29].delete()
result = checkGeometry()

Line[9].angle='85'


Line[10].angle='85'


Line[10].angle='80'


Line[9].angle='80'


Line[13].angle='80'


Line[11].angle='80'


saveProject()

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[7],
                            Point[8]],
                  nature=Nature['STANDARD'])

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['STATOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[12],
                            Point[6]],
                  nature=Nature['STANDARD'])

saveProject()

ParameterGeom['R1'].expression='0.9'


ParameterGeom['R1'].expression='1.'


ParameterGeom['R1'].expression='0.3'


ParameterGeom['R1'].expression='0.75'


buildFaces()

saveProject()

result = FaceAutomatic[5,1,3,4,2].propagate(transformation=Transf['PROPAGATION_STATOR'],
          repetitionNumber=11,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

saveProject()

result = FaceAutomatic[6,8,7].propagate(transformation=Transf['PROPAGATION_ROTOR'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

saveProject()

FaceAutomatic[1,20,30,28,29,27,26,25,24,23,22,21].region=RegionFace['STATOR_IRON']


FaceAutomatic[65,64,6,72,71,70,69,68,67,66].region=RegionFace['ROTOR_IRON']


ParameterGeom['MANGNET_ANGLE'].expression='15'


Face[8].region=RegionFace['MAGNET_1']


startMacroTransaction()
Face[75].region=RegionFace['MAGNET_8']

Face[76].region=RegionFace['MAGNET_7']

Face[77].region=RegionFace['MAGNET_6']

Face[78].region=RegionFace['MAGNET_5']

Face[74].region=RegionFace['MAGNET_9']

Face[79].region=RegionFace['MAGNET_4']

Face[80].region=RegionFace['MAGNET_3']

Face[81].region=RegionFace['MAGNET_2']

Face[73].region=RegionFace['MAGNET_10']

endMacroTransaction()

saveProject()

FaceAutomatic[42,3,47,37].region=RegionFace['PH_A_M']


FaceAutomatic[31,4,36,48].region=RegionFace['PH_A_P']


FaceAutomatic[41,51,34,46].region=RegionFace['PH_C_M']


FaceAutomatic[52,40,45,35].region=RegionFace['PH_C_P']


FaceAutomatic[33,43,38,50].region=RegionFace['PH_B_M']


FaceAutomatic[49,39,44,32].region=RegionFace['PH_B_P']


saveProject()

FaceAutomatic[57,13,58,14,59,15,60,16,61,17,62,18,63,19,2,5,53,9,54,10,55,11,56,12,91].region=RegionFace['STATIC_AIR']


FaceAutomatic[85,84,83,82,7,90,89,88,87,86].region=RegionFace['MOBILE_AIR']


saveProject()

lastInstance = InfiniteBoxDisc(DISCOID=['EXT_STAT_D',
                         'EXT_STAT_D*1.2'])

buildFaces()

FaceAutomatic[94,93].region=RegionFace['STATIC_AIR']


Face[94].region=RegionFace['INFINITE']


Face[94].color=Color['Blue_Light']


RegionFace['INFINITE'].color=Color['Blue_Dark']


saveProject()

saveProject()

