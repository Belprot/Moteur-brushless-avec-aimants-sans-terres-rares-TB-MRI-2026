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

#! Tue May 12 17:41:03 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

saveProjectAs('../MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

MeshPoint['AIR'].value='2.5'


MeshPoint['AIR_ENCOCHE'].value='0.8'


MeshPoint['MAGNET'].value='0.7'


MeshPoint['ROTOR_IRON'].delete()
saveProject()

lastInstance = VariationParameterPilot(name='POS_INIT',
                        referenceValue=-3.0)

saveProject()

#! Tue May 12 18:33:16 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

Scenario(name='Scenario_1')

startMacroTransaction()

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                  intervals=[IntervalStepNumber(minValue=0.0,
                                                                                maxValue=0.06,
                                                                                stepNumber=50)]))

Scenario['Scenario_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                  intervals=[IntervalStepValue(minValue=31.8,
                                                                               maxValue=32.2,
                                                                               stepValue=0.1)]))

endMacroTransaction()

Scenario['Scenario_1'].printConfiguration(mode=-1)

Scenario['SCENARIO_1'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['SCENARIO_1'].name='COUPLE_RELUCTANT'
endMacroTransaction()

Scenario['COUPLE_RELUCTANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_RELUCTANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=0.01,
                                                                                      stepNumber=50)])
endMacroTransaction()

Scenario['COUPLE_RELUCTANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

saveProject()

saveProject()

saveProject()

#! Tue May 12 19:09:48 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

#! Tue May 12 19:47:17 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.8,
                                                                                 limitMax=32.2),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = PowerBalanceAllSubSystem(interval=EvolutivePath(parameterSet=[SetParameterFixed(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                currentValue=32.2),
                                                              SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                    limitMin=0.0,
                                                                                    limitMax=0.01)]),
                         result='PowerBalance_1')

displayIsolines()

displayIsolines()

saveProject()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='TENSION_INDUITE')

startMacroTransaction()

Scenario['TENSION_INDUITE'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.01,
                                                                                     stepNumber=50)]))

endMacroTransaction()

Scenario['TENSION_INDUITE'].printConfiguration(mode=-1)

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=75)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.010135135135135,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=91)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

Curve2d['EVOLUTIVECURVE2D_2'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_3'],
                 component='U(RESISTOR_1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

Curve2d['SPECTRUM'].visible=0

result = SpectrumAnalysis(curve=Curve2d['EXTRAPOLATED_CURVE'],
                 component='U(RESISTOR_1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

Curve2d['EXTRAPOLATED_CURVE'].visible=0

Curve2d['EXTRAPOLATED_CURVE1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_RELUCTANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                        intervals=[IntervalStepNumber(minValue=0.0,
                                                                                      maxValue=0.03,
                                                                                      stepNumber=151)])
endMacroTransaction()

saveProject()

Scenario['COUPLE_RELUCTANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['TENSION_INDUITE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                       intervals=[IntervalStepNumber(minValue=0.0,
                                                                                     maxValue=0.03,
                                                                                     stepNumber=151)])
endMacroTransaction()

Scenario['TENSION_INDUITE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

