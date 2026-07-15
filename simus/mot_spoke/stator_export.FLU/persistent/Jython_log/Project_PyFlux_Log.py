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

saveProjectAs('stator_export.FLU')

FaceAutomatic[66,70,7,68,64,65,69,67].deleteForce()
Line[345,348,277,342,351,328,279,284,329,349,323,322,340,341,283,325,331,344,332,330,334,333,336,337,335,278,282].delete()
Line[347,346,339,338,285,343,281,280].delete()
PointCoordinates[271,275,265,272,274,270,285,241,284,278,264,276,273,279,277,248,280,261,263,287,245,266,244,243,286,268,246,269,262,281,247,282,283].delete()
PointCoordinates[261,263,268,269].delete()
PointCoordinates[268,269,263,261].deleteForce()
saveProject()

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['INT_STAT_D/2',
                      '0'],
                 nature=Nature['STANDARD'])

Point[26].mesh=MeshPoint['AIR_GAP']


Point[26].color=Color['Pink']


lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[26],
                      Point[1]],
            nature=Nature['STANDARD'])

buildFaces()

result = checkGeometry()

FaceAutomatic[6].delete()
LineArcPivotCoord[15].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[26],
                            Point[3]],
                  nature=Nature['STANDARD'])

FaceAutomatic[4].delete()
FaceAutomatic[2].delete()
Line[22,25,19,21,14,17,6,3,28,10,11,1,26,18].delete()
LineSegment[1].delete()
LineSegment[1].deleteForce()
PointCoordinates[20,4,10,21,25,9,19,17,7,16,15,8].delete()
buildFaces()

Face[1].region=RegionFace['STATOR_IRON']


Face[1].color=Color['Turquoise']


saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorOuterSlot.PFM')

saveProject()

