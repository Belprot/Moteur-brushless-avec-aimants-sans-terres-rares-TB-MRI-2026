#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\mot_spoke_v6.8_export.FLU\persistent\Jython_log\Project_PyFlux_Log_25.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('mot_spoke_v6.8_export.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

TransfRotation3AnglesPivotCoord['TRS_ROTOR_1'].deleteForce()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[241],
                      Point[270]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[270],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[269],
                      Point[268]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[244]],
            nature=Nature['STANDARD'])

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
TransfRotation3AnglesPivotCoord['PROPAGATION_STATOR'].deleteForce()
LineArcPivotCoord[326].delete()
LineArcPivotCoord[327].delete()
PointCoordinates[267].delete()
saveProject()

#! Tue Jul 14 10:25:04 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.8_export.FLU')

FaceAutomatic[3,5,1,4,2].delete()
Line[29,7,27,13,5,9,12,2,4,20,16,8,24,23,22,25,19,21,14,17,3,6,1,28,10,11,15,26,18].delete()
buildFaces()

LineSegment[329,284].delete()
LineSegment[329,284].deleteForce()
LineSegment[337].delete()
LineSegment[337].deleteForce()
LineSegment[335].delete()
LineSegment[336].delete()
PointCoordinates[272].delete()
PointCoordinates[278].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[270],
                      Point[265]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[269],
                      Point[246]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[262],
                      Point[268]],
            nature=Nature['STANDARD'])

LineArcPivotCoord[328].delete()
PointCoordinates[274].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[244],
                            Point[243]],
                  nature=Nature['STANDARD'])

FaceAutomatic[69,67].delete()
Line[285,338,334,330,332,325].delete()
Line[333,346,339,347,281,343,280].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[241],
                            Point[271]],
                  nature=Nature['STANDARD'])

PointCoordinates[24,11,13,12,6,14,287,245,261,263,264,273,284,276,266,19,17,280,279,277,248,25,7,9,8,16,15,3,5,18,2,1,4,20,21,10,23,22].deleteForce()
buildFaces()

Face[1].region=RegionFace['MAGNET_1']


Face[1].color=Color['Turquoise']


Face[2].region=RegionFace['NON_MAG_MAT']


Face[2].color=Color['Turquoise']


Face[2].color=Color['Green_Dark']


Face[1].color=Color['Yellow']


FaceAutomatic[4,3,68].region=RegionFace['MOBILE_AIR']


saveProject()

saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/mot_spoke_v6_8',
                           is_symmetric=1,
                           faces_yoke=[Face[7]],
                           faces_mag=[Face[1]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['0',
                      '0'],
                 nature=Nature['STANDARD'])

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/mot_spoke_v6_8_x.xls',
                           is_symmetric=1,
                           faces_yoke=[Face[7]],
                           faces_mag=[Face[1]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

saveProject()

