#! Flux2D 25.0
#! Tue Jul 07 18:52:08 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

displayIsovalues()

Line[114,140,157,174,57,191,63,69,208,33,39,45,51,104,24,25,259,242,225,75,81,87,18,7,354,318,68,74,319,80,320,86,321,92,26,27,311,32,312,38,313,352,44,314,315,50,56,316,62,317].setInvisible()

Line[114,140,157,174,57,191,63,69,208,33,39,45,51,104,24,25,259,242,225,75,81,87,18,7,354,318,68,74,319,80,320,86,321,92,26,27,311,32,312,38,313,352,44,314,315,50,56,316,62,317,335,332,329,325,322,285,349,345,342,339].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mot_ref\moteur_ref_plan.png',width=1500,height=1500)
saveProject()

#! Thu Jul 16 17:20:58 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

exportDXF(fileName='../../documentation_produite/ref_NdFeB')

exportDXF(fileName='../../documentation_produite/mot_ref_NdFeB')

saveProject()

#! Wed Jul 22 09:52:41 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

saveProjectAs('../mot_ref_smfen/mot_ref_smfen_3mm.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

startMacroTransaction()
Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='0.75',
                                                                mur='1.15')

Material['N35H_MAGNET'].name='SP13_MAGNET : SmFeN'

endMacroTransaction()

saveProject()

ParameterGeom['ROTOR_DIA'].expression='63'


ParameterGeom['MAGNET_THICK'].expression='4'


ParameterGeom['ROTOR_DIA'].expression='62'


ParameterGeom['MAGNET_THICK'].expression='4.5'


saveProjectAs('../mot_ref_smfen/mot_ref_smfen_4_5mm.FLU')

meshDomain()

startMacroTransaction()
Scenario['412RPM_5_65A'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                    intervals=[IntervalStepNumber(minValue=0.0,
                                                                                  maxValue=0.02,
                                                                                  stepNumber=51)])
Scenario['412RPM_5_65A'].name='600RPM_5_65A'
endMacroTransaction()

startMacroTransaction()
Scenario['600RPM_5_65A'].pilots['SPEED']=MonoValue(parameter=VariationParameter['SPEED'],
                                                   value=600.0)
endMacroTransaction()

SensorPonctual[ALL].deleteForce()
saveProject()

