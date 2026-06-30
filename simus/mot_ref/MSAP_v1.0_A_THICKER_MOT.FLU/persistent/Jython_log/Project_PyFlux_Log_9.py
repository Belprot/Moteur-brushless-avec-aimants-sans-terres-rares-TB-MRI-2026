#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v1\MSAP_v1.0_A_MOT.FLU\persistent\Jython_log\Project_PyFlux_Log_8.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Wed May 13 18:33:46 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

saveProject()

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=102.5,
                                                                                 limitMax=150.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

saveProject()

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='7.5'


ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_THICK'].expression='7'


ParameterGeom['TOOTH_THICK'].expression='7.5'


ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_LEN'].expression='3'


ParameterGeom['TOOTH_TIP_LEN'].expression='3.2'


saveProjectAs('MSAP_v1.0_A_THICKER_MOT.FLU')

meshLines()

meshFaces()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='MSAP_v1.0_A_THICKER_MOT.FLU')

saveProject()

saveProject()

saveProject()

#! Wed May 13 20:34:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

Scenario['COUPLE_FCT_COURANT'].continueToSolve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU',
                                               option='IterateOnNonConvergentSteps')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=102.5,
                                                                                 limitMax=150.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.005)]),
                 formula=['TorqueElecMag(ROTOR)'])

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.01,
                                                                                        stepNumber=51)])
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=100.0,
                                                                                          stepValue=2.5)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

saveProject()

#! Thu May 14 07:48:28 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=100.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Thu May 14 19:21:52 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

result = checkGeometry()

meshDomain()

result = checkGeometry()

result = checkPhysic()

checkProject()

deleteMesh()

startMacroTransaction()
ParameterGeom['MAGNET_ANGLE'].expression='32.5'

ParameterGeom['MAGNET_ANGLE'].name='MAGNET_ANGLE : Thicker 32.5 mm'

endMacroTransaction()

meshDomain()

startMacroTransaction()
Scenario['PERIODE_4'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                         intervals=[IntervalStepValue(minValue=32.0,
                                                                                      maxValue=33.0,
                                                                                      stepValue=0.1)])
Scenario['PERIODE_4'].name='ONDULATION_COUPLE'
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

VariationParameter['CURRENT'].name='CURRENT : Courant de ref 5.65 A'


DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                                 intervals=[IntervalStepValue(minValue=32.0,
                                                                                              maxValue=33.0,
                                                                                              stepValue=0.25)])
endMacroTransaction()

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.01,
                                                                                       stepNumber=51)])
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['ONDULATION_COUPLE'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                         intervals=[IntervalStepNumber(minValue=0.0,
                                                                                       maxValue=0.01,
                                                                                       stepNumber=101)])
endMacroTransaction()

Scenario['ONDULATION_COUPLE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=32.0,
                                                                                 limitMax=33.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.01)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Thu May 21 08:40:00 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['ONDULATION_COUPLE'],
                  parameterValue=['MAGNET_ANGLE=32.5',
                                  'TIME=0.01'])

displayIsovalues()

displayIsolines()

displayIsolines()

displayIsovalues()

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

DeleteAllResults(deletePostprocessingResults='yes')

deleteMesh()

result = FaceAutomatic[43].computeAreafaces()

result = FaceAutomatic[9].computeAreafaces()

VariationParameter['TURNS_NBR'].referenceValue=56.0


Scenario(name='aaa')

startMacroTransaction()

Scenario['aaa'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                           intervals=[IntervalStepNumber(minValue=0.0,
                                                                         maxValue=0.02,
                                                                         stepNumber=21)]))

endMacroTransaction()

Scenario['aaa'].printConfiguration(mode=-1)

VariationParameter['TURNS_NBR'].name='TURNS_NBR_cOIL'


startMacroTransaction()
RegionFace['PH_A_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

RegionFace['PH_A_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH1']))

RegionFace['PH_B_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

RegionFace['PH_B_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH2']))

RegionFace['PH_C_M'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DNegative(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

RegionFace['PH_C_P'].magneticTransient2D=MagneticTransient2DFaceCoilConductor(coilConductor=CoilConductor2DPositive(turnNumber='4*TURNS_NBR_COIL',
                                                                                                                    seriesParallel=AllInSeries(),
                                                                                                                    electricComponent=CoilConductor['PH3']))

endMacroTransaction()

meshDomain()

Scenario['AAA'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_1'],
                            Groupspatial['S_MAGNET_10'],
                            Groupspatial['S_MAGNET_3'],
                            Groupspatial['S_MAGNET_2'],
                            Groupspatial['S_MAGNET_5'],
                            Groupspatial['S_MAGNET_4'],
                            Groupspatial['S_MAGNET_6'],
                            Groupspatial['S_MAGNET_7'],
                            Groupspatial['S_MAGNET_9'],
                            Groupspatial['S_MAGNET_8']])

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=28.25


Scenario['AAA'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['S_MAGNET_1'],
                            Groupspatial['S_MAGNET_10'],
                            Groupspatial['S_MAGNET_2'],
                            Groupspatial['S_MAGNET_3'],
                            Groupspatial['S_MAGNET_4'],
                            Groupspatial['S_MAGNET_5']])

displayIsovalues()

lastInstance = ArrowSpatialGroup(name='ARROWS_1',
                  forceVisibility='yes',
                  group=[Groupspatial['S_MAGNET_1'],
                         Groupspatial['S_MAGNET_10'],
                         Groupspatial['S_MAGNET_3'],
                         Groupspatial['S_MAGNET_2'],
                         Groupspatial['S_MAGNET_7']],
                  formula='B')

displayArrows()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

VariationParameter['CURRENT'].referenceValue=0.0


Scenario['AAA'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

displayIsolines()

displayIsolines()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

DeleteAllResults(deletePostprocessingResults='yes')

Scenario(name='AAA_1')

startMacroTransaction()

Scenario['AAA_1'].addPilot(pilot=MultiValues(parameter=VariationParameter['TIME'],
                                             intervals=[IntervalStepNumber(minValue=0.0,
                                                                           maxValue=0.03,
                                                                           stepNumber=61)]))

endMacroTransaction()

Scenario['AAA_1'].printConfiguration(mode=-1)

startMacroTransaction()
SolvingOptions['SOLVING_OPTIONS'].parametersLinearSystemSolvers=ParametersLinearSystemSolvers(linearSystemSolverChoice=LinearSystemSolverAutomatic(),
                                                                                              preLinearSolverChoice=PreLinearSolverAutomatic(),
                                                                                              parametersDirect=ParametersDirectAutomatic(),
                                                                                              parametersIterative=ParametersIterativeAutomatic())

SolvingOptions['SOLVING_OPTIONS'].newtonRaphsonParameters=ParametersNewtonRaphson(precisionType=ParametersNewtonRaphsonThresholdAutomatic(),
                                                                                  stopSolve='stopTransientSolving',
                                                                                  relaxationFactorComputationMethod=ParametersNewtonRaphsonRelaxationFactorComputationMethodOptimal())

endMacroTransaction()

Scenario['AAA_1'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.01,
                                                                                 limitMax=0.03)]),
                 formula=['U(PH1)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_2'],
                 component='U(PH1)',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['TIME']=MultiValues(parameter=VariationParameter['TIME'],
                                                          intervals=[IntervalStepNumber(minValue=0.0,
                                                                                        maxValue=0.02,
                                                                                        stepNumber=101)])
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalListValues(minValue=0.0,
                                                                                           maxValue=28.25,
                                                                                           values=[0.0, 2.825, 5.65, 11.3, 16.95, 22.6, 28.25])])
Scenario['COUPLE_FCT_COURANT'].name='COUPLE_FCT_COURANT : 0.5*Iref, Iref, 2Iref, ... 5Iref'
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=28.25),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['U(PH1)',
                          'U(PH2)',
                          'U(PH3)'])

EvolutiveCurve3D(name='EvolutiveCurve3D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=28.25),
                                                           SetParameterXVariable(paramEvol=VariationParameter['TIME'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=0.02)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

