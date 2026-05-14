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

saveProjectAs('MSAP_v1.2.FLU')

lastInstance = RegionFace(name='STATOR_FERRO',
           visibility=Visibility['VISIBLE'],
           color=Color['Grey'])

lastInstance = RegionFace(name='AIR',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue_Light'])

lastInstance = RegionFace(name='COIL_1',
           visibility=Visibility['VISIBLE'])

lastInstance = RegionFace(name='COIL_2',
           visibility=Visibility['VISIBLE'],
           color=Color['Blue'])

lastInstance = RegionFace(name='COIL_3',
           visibility=Visibility['VISIBLE'],
           color=Color['Red'])

RegionFace['COIL_1'].color=Color['Green']


assignRegionToFaces(face=[Face[7],
                          Face[6]],
                    region=RegionFace['AIR'])

assignRegionToFaces(face=[Face[1],
                          Face[3],
                          Face[4],
                          Face[26],
                          Face[16],
                          Face[17],
                          Face[14],
                          Face[19]],
                    region=RegionFace['COIL_1'])

assignRegionToFaces(face=[Face[27],
                          Face[24],
                          Face[25],
                          Face[22],
                          Face[10],
                          Face[13],
                          Face[12],
                          Face[15]],
                    region=RegionFace['COIL_2'])

assignRegionToFaces(face=[Face[2],
                          Face[9],
                          Face[8],
                          Face[11],
                          Face[23],
                          Face[20],
                          Face[21],
                          Face[18]],
                    region=RegionFace['COIL_3'])

assignRegionToFaces(face=[Face[5]],
                    region=RegionFace['STATOR_FERRO'])

saveProject()

ParameterGeom['S3'].expression='3'


ParameterGeom['S5'].expression='0.5'


saveProject()

ParameterGeom['S4'].expression='3'


ParameterGeom['S5'].expression='1'


ParameterGeom['S6'].expression='2'


ParameterGeom['S3'].expression='2'


saveProject()

