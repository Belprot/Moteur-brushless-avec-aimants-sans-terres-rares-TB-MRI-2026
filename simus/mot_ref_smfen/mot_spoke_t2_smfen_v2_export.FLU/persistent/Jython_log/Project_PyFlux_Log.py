#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\mot_spoke\..\mot_ref_smfen\mot_spoke_t2_smfen_v2.FLU\persistent\Jython_log\Project_PyFlux_Log_30.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2.FLU')

result = FaceAutomatic[7,64,70,66,65].propagate(transformation=Transf['TRS_ROTOR_2'],
          repetitionNumber=9,
          buildingOption='FacesWithMeshGenerator',
          regionPropagation='None')

buildFaces()

FaceAutomatic[106,7,65,76,114,75,113,74,112,73,111,72,110,71,109,69,108,107,67,68].region=RegionFace['ROTOR_IRON']


lastInstance = Material(name='ALU',
         propertyBH=PropertyBhLinear(mur='1'))

FaceAutomatic[105,66,97,98,99,100,101,102,103,104].region=RegionFace['NON_MAG_MAT']


FaceAutomatic[105,66,97,98,99,100,101,102,103,104].color=Color['Black']


RegionFace['NON_MAG_MAT'].magneticTransient2D=MagneticTransient2DFaceMagnetic(material=Material['ALU'])


RegionFace['NON_MAG_MAT'].color=Color['Green_Dark']


FaceAutomatic[85,115,64,77,78,79,116,80,81,82,83,84].region=RegionFace['MOBILE_AIR']


meshDomain()

deleteMesh()

Face[96].region=RegionFace['MAGNET_2']


Face[96].color=Color['Turquoise']


Face[95].region=RegionFace['MAGNET_3']


Face[92].region=RegionFace['MAGNET_4']


Face[91].region=RegionFace['MAGNET_5']


Face[90].region=RegionFace['MAGNET_6']


Face[89].region=RegionFace['MAGNET_7']


Face[88].region=RegionFace['MAGNET_8']


Face[87].region=RegionFace['MAGNET_9']


Face[86].region=RegionFace['MAGNET_10']


Face[86].color=Color['Turquoise']


Face[96].color=Color['Magenta']


Face[86].color=Color['Magenta']


saveProject()

saveProject()

saveProjectAs('../mot_ref_smfen/mot_spoke_t2_smfen_v2_export.FLU')

TransfRotation3AnglesPivotCoord['PROPAGATION_STATOR'].deleteForce()
TransfRotation3AnglesPivotCoord['TRS_ROTOR_2'].deleteForce()
FaceAutomatic[3,1,4,2,5].delete()
Line[8,29,7,27,2,15,12,20,24,23,22,25,21,14,19,18,26,1,28,10,3].delete()
Line[6,11,13,5,9,4,16,17].delete()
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
                      Point[244]],
            nature=Nature['STANDARD'])

buildFaces()

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
FaceAutomatic[1].delete()
FaceAutomatic[65].delete()
LineSegment[335].delete()
LineSegment[337].delete()
LineSegment[337].deleteForce()
LineSegment[329].delete()
LineSegment[329].deleteForce()
Line[285,343,281,332,333,330,336].delete()
LineSegment[334].delete()
LineArcPivotCoord[325].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[241],
                            Point[271]],
                  nature=Nature['STANDARD'])

LineSegment[335].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[265],
                      Point[270]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[269]],
            nature=Nature['STANDARD'])

LineArcPivotCoord[328].delete()
lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[244],
                            Point[243]],
                  nature=Nature['STANDARD'])

PointCoordinates[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,242,245,248,261,263,264,266,267,273,276,278,284,287].delete()
PointCoordinates[245].delete()
PointCoordinates[245,287,263,261].deleteForce()
saveProject()

buildFaces()

Line[ALL].setVisible()

LineArcPivotCoord[326].delete()
LineArcPivotCoord[326].deleteForce()
LineArcPivotCoord[327].delete()
Face[3].region=RegionFace['MAGNET_1']


Face[3].color=Color['Turquoise']


Face[2].region=RegionFace['NON_MAG_MAT']


Face[2].color=Color['Turquoise']


Face[4].region=RegionFace['MOBILE_AIR']


Face[2].color=Color['Green_Dark']


saveProject()

Face[3].color=Color['Yellow']


saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/cocluche',
                           is_symmetric=1,
                           faces_yoke=[Face[2],
                                       Face[7]],
                           faces_mag=[Face[3]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/cocluche2.xls',
                           is_symmetric=1,
                           faces_yoke=[Face[7]],
                           faces_mag=[Face[3]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

saveProject()

