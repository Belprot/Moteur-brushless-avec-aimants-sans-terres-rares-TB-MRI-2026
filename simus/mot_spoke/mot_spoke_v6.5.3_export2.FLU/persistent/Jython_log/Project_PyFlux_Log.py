#! Flux2D 25.0
#! Mon Jul 13 15:17:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

FaceAutomatic[ALL].setVisible()

saveProject()

#! Mon Jul 13 15:45:53 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3.FLU')

saveProjectAs('mot_spoke_v6.5.3_export2.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

TransfRotation3AnglesPivotCoord['PROPAGATION_STATOR'].deleteForce()
TransfRotation3AnglesPivotCoord['TRS_ROTOR_4'].deleteForce()
LineArcPivotCoord[326].delete()
FaceAutomatic[3,1,5,2,4].delete()
deleteMesh()

FaceAutomatic[3,1,4,2,5].deleteForce()
Line[8,29,27,15,5,13,9,7,12,4,2,20,16,24,23,22,25,19,21,14,17,3,6,1,28,10,11,26,18].deleteForce()
LineArcPivotCoord[327,326].deleteForce()
saveProject()

FaceAutomatic[67,7,65,70,69,68,64].deleteForce()
FaceAutomatic[66].delete()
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

LineSegment[332].delete()
LineArcPivotCoord[344].delete()
LineSegment[336].delete()
LineSegment[337].delete()
lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[272],
                      Point[270]],
            nature=Nature['STANDARD'])

LineSegment[284].delete()
LineSegment[329].delete()
LineArcPivotCoord[328].delete()
LineSegment[280].delete()
LineArcPivotCoord[281].delete()
LineSegment[343].delete()
LineSegment[285].delete()
LineSegment[324].delete()
LineArcPivotCoord[339].delete()
LineSegment[347].delete()
LineSegment[338].delete()
LineSegment[346].delete()
LineSegment[283].delete()
LineSegment[333].delete()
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

lastInstance = LineArcPivotCoord(color=Color['Grey'],
                  visibility=Visibility['VISIBLE'],
                  coordSys=CoordSys['ROTOR'],
                  pivotCoord=['0',
                              '0'],
                  defPoint=[Point[244],
                            Point[243]],
                  nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[246],
                      Point[269]],
            nature=Nature['STANDARD'])

lastInstance = LineSegment(color=Color['Grey'],
            visibility=Visibility['VISIBLE'],
            defPoint=[Point[268],
                      Point[262]],
            nature=Nature['STANDARD'])

LineSegment[3].delete()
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

saveProject()

buildFaces()

Face[2].region=RegionFace['ROTOR_IRON']


Face[2].color=Color['Turquoise']


FaceAutomatic[7,4,5,6].region=RegionFace['MOBILE_AIR']


Face[3].region=RegionFace['MAGNET_1']


Face[3].color=Color['Turquoise']


Face[2].color=Color['Grey']


Face[3].color=Color['Yellow']


FaceAutomatic[1].delete()
FaceAutomatic[94].delete()
saveProject()

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnet.PFM')

InfiniteBoxDisc['InfiniteBoxDisc'].delete()
CreateFluxMotorInnerMagnet(res_file_name='saffsafd',
                           is_symmetric=1,
                           faces_yoke=[Face[2]],
                           faces_mag=[Face[3]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

PointCoordinates[24,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,242,245,248,261,263,264,266,267,273,275,276,277,278,279,280,284,287,291,292].delete()
PointCoordinates[274].delete()
saveProject()

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/cococo',
                           is_symmetric=1,
                           faces_yoke=[Face[2]],
                           faces_mag=[Face[3]],
                           lines_mag=[Line[7]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

CreateFluxMotorInnerMagnet(res_file_name='../../../../Downloads/cococo2.xls',
                           is_symmetric=1,
                           faces_yoke=[Face[2]],
                           faces_mag=[Face[3]],
                           lines_mag=[Line[323]],
                           cs_mag=[CoordSys['XY1']],
                           is_conseq=0)

loadMacro(fileName='C:/Program Files/Altair/2025/flux/Extensions/Macros/Macros_FluxMotor/CreateFluxMotorInnerMagnetWithGeometricParameter.PFM')

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococo',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['XY1']],
                                                 is_conseq=0)

startMacroTransaction()
ParameterGeom['ALPHA_DEG'].name='degreeALPHA_DEG'

ParameterGeom['ANG_FB'].name='degreeANG_FB'

ParameterGeom['BETA_DEG'].name='degreeBETA_DEG'

endMacroTransaction()

ParameterGeom['OFST_A'].delete()
saveProject()

ParameterGeom['DEGREEALPHA_DEG'].name='ALPHA_DEG'


ParameterGeom['DEGREEANG_FB'].name='ANG_FB_DEG'


ParameterGeom['DEGREEBETA_DEG'].name='BETA_DEG'


startMacroTransaction()
ParameterGeom['BETA_DEG'].name='BETA_DEG : degree'

ParameterGeom['ANG_FB_DEG'].name='ANG_FB_DEG : degree'

ParameterGeom['ALPHA_DEG'].name='ALPHA_DEG : degree'

endMacroTransaction()

saveProject()

saveProject()

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococo3.xls',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['XY1']],
                                                 is_conseq=0)

ParameterGeom['BETA'].name='BETA : 1'


ParameterGeom['ALPHA'].name='ALPHA : 1'


saveProject()

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococo4.xls',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['XY1']],
                                                 is_conseq=0)

ParameterGeom['BETA'].name='BETA : rad'


ParameterGeom['ALPHA'].name='ALPHA : rad'


saveProject()

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococo5.xls',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['XY1']],
                                                 is_conseq=0)

saveProject()

#! Mon Jul 13 17:57:35 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_spoke/mot_spoke_v6.5.3_export2.FLU')

lastInstance = PointCoordinates(color=Color['Grey'],
                 visibility=Visibility['VISIBLE'],
                 coordSys=CoordSys['ROTOR'],
                 uvw=['0',
                      '0'],
                 nature=Nature['STANDARD'])

ParameterGeom['BETA'].name='BETA : 1'


ParameterGeom['ALPHA'].name='ALPHA : 1'


saveProject()

CreateFluxMotorInnerMagnetWithGeometricParameter(res_file_name='../../../../Downloads/cocococococ',
                                                 is_symmetric=1,
                                                 faces_yoke=[Face[2]],
                                                 faces_mag=[Face[3]],
                                                 lines_mag=[Line[323]],
                                                 cs_mag=[CoordSys['ROTOR']],
                                                 is_conseq=0)

saveProject()

