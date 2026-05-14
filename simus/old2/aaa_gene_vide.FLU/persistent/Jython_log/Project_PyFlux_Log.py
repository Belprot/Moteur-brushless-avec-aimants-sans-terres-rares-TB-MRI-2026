#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\aaa_gene_vide.FLU\persistent\Jython_log\Project_PyFlux_Log_5.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

convertApplicationToMagneticTransient(projectName='aaa_gene_vide')

exportCircuit(filename='aaa_gene_vide_log1.xcir')

storeCircuitLinks()

DeleteElectricCircuit(deleteStrandedConductor='YES')

importCircuit(filename='aaa_gene_vide_log1.xcir',
              importValue=1,
              ImportFELink=1)


restoreCircuitLinks()

Resistor[ALL].resistance='1e7'


CoilConductor['COILCONDUCTOR_1'].name='Ph1'


CoilConductor['COILCONDUCTOR_2'].name='Ph2'


CoilConductor['COIL_PH_C'].name='Ph3'


CoilConductor['PH3'].name='aa'


CoilConductor['COILCONDUCTOR_3'].name='Ph3'


startMacroTransaction()
RegionFace['PH_A_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

RegionFace['PH_A_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

endMacroTransaction()

startMacroTransaction()
RegionFace['PH_B_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

RegionFace['PH_B_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

endMacroTransaction()

startMacroTransaction()
RegionFace['PH_C_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

RegionFace['PH_C_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='TURNS_NBR',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

endMacroTransaction()

CoilConductorImposedCurrent['AA','COIL_PH_A','COIL_PH_B'].deleteForce()
saveProject()

result = FaceAutomatic[31].computeAreafaces()

result = FaceAutomatic[9].computeAreafaces()

deleteMesh()

result = FaceAutomatic[32].computeAreafaces()

VariationParameter['TURNS_NBR'].referenceValue=62.0


lastInstance = VariationParameterPilot(name='speed',
                        referenceValue=600.0)

MechanicalSet['ROTOR'].kinematics=RotatingImposedSpeed(velocity='SPEED',
                                                       initialPosition='0')


Scenario(name='periode_et_demi')

startMacroTransaction()

Scenario['periode_et_demi'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=31)]))

endMacroTransaction()

Scenario['periode_et_demi'].printConfiguration(mode=-1)

meshDomain()

#! Tue May 12 14:03:50 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

ParameterGeom['MANGNET_ANGLE'].name='MAGNET_ANGLE'


ParameterGeom['MANGNET_THICK'].name='MAGNET_THICK'


saveProject()

#! Tue May 12 16:38:13 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Tue May 12 17:21:57 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['PERIODE_ET_DEMI'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['SPEED'].name='SPEED_RPM'


saveProject()

