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

Scenario['PERIODE_ET_DEMI'].solve(projectName='aaa_gene_vide.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)'])

EvolutiveCurve2D(name='EvolutiveCurve2D_3',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_3'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

EvolutiveCurve2D(name='EvolutiveCurve2D_4',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.02,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_4)'])

EvolutiveCurve2D(name='EvolutiveCurve2D_5',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(RESISTOR_1)',
                          'U(RESISTOR_2)',
                          'U(RESISTOR_3)',
                          'U(RESISTOR_4)',
                          'U(RESISTOR_5)',
                          'U(RESISTOR_6)'])

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('aaa_mot.FLU')

exportCircuit(filename='aaa_mot_log1.xcir')

storeCircuitLinks()

DeleteElectricCircuit(deleteStrandedConductor='YES')

importCircuit(filename='aaa_mot_log1.xcir',
              importValue=1,
              ImportFELink=1)


restoreCircuitLinks()

CurrentSource['CURRENTSOURCE_1'].rmsModulus='Sqrt(2)*CURRENT*Sin(2*pi()*TIME*5*SPEED/60)'


CurrentSource['CURRENTSOURCE_2'].rmsModulus='Sqrt(2)*CURRENT*Sin(2*pi()*TIME*5*SPEED/60-2*pi()/3)'


saveProject()

Application[2].transientInitialization=TransientInitializationStaticComputation()


Scenario(name='periode')

startMacroTransaction()

Scenario['periode'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                               intervals=[IntervalStepNumber(minValue=0.0,
                                                                             maxValue=0.02,
                                                                             stepNumber=11)]))

endMacroTransaction()

Scenario['periode'].printConfiguration(mode=-1)

Scenario['PERIODE'].solve(projectName='aaa_mot.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['I(PH1)',
                          'I(PH2)',
                          'I(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=5.65


Scenario['PERIODE'].solve(projectName='aaa_mot.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

lastInstance = VariationParameterPilot(name='pos_ini',
                        referenceValue=0.0)

MechanicalSet['ROTOR'].kinematics=RotatingImposedSpeed(velocity='SPEED',
                                                       initialPosition='POS_INI')


Scenario(name='PERIODE_1')

startMacroTransaction()

Scenario['PERIODE_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.02,
                                                                               stepNumber=4)]))

Scenario['PERIODE_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INI'],
                                                 intervals=[IntervalStepValue(minValue=0.0,
                                                                              maxValue=36.0,
                                                                              stepValue=6.0)]))

endMacroTransaction()

Scenario['PERIODE_1'].printConfiguration(mode=-1)

Scenario['PERIODE_1'].solve(projectName='aaa_mot.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=36.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=36.0),
                                                           SetParameterYVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='PERIODE_2')

startMacroTransaction()

Scenario['PERIODE_2'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                                 intervals=[IntervalStepNumber(minValue=0.0,
                                                                               maxValue=0.02,
                                                                               stepNumber=4)]))

Scenario['PERIODE_2'].addPilot(pilot=MultiValues(parameter=VariationParameter['POS_INI'],
                                                 intervals=[IntervalStepValue(minValue=-9.0,
                                                                              maxValue=9.0,
                                                                              stepValue=3.0)]))

endMacroTransaction()

Scenario['PERIODE_2'].printConfiguration(mode=-1)

Scenario['PERIODE_2'].solve(projectName='aaa_mot.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['POS_INI'],
                                                                                 limitMin=-9.0,
                                                                                 limitMax=9.0),
                                                           SetParameterYVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['POS_INI'].referenceValue=-3.0


saveProject()

saveProject()

