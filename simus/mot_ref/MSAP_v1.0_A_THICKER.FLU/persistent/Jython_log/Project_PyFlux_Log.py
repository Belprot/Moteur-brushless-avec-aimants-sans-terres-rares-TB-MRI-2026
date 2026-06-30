#! Flux2D 25.0
#! Fri May 29 10:37:51 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

Curve2d['PROPMAG_ST52_ROTOR_IRON_1'].visible=0

Curve2d['PROPMAG_N35H_MAGNET_1'].visible=0

Curve2d['PROPMAG_COGENT_M400_50A_50HZ_1'].visible=0

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_1'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

#! Mon Jun 01 20:53:21 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayArrows()

displayIsovalues()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\vecteurs_induction_aimants.png',width=1500,height=1000)
saveProject()

#! Tue Jun 02 11:24:09 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

displayArrows()

Line[ALL].setInvisible()

FaceAutomatic[92,93,12,57,13,58,14,59,15,60,6,83,70,71,61,16,62,63,18,17,19,2,82,72,64,53,5,56,11,55,10,66,67,68,69,65,54,9].setInvisible()

FaceAutomatic[94].setInvisible()

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\Topologie_ref.png',width=1500,height=1500)
DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

result = SpectrumAnalysis(curve=Curve2d['EVOLUTIVECURVE2D_1'],
                 component='TorqueElecMag(ROTOR)',
                 cycle=FullCycle(),
                 numberHarmonics=150,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

Curve2d['SPECTRUM'].visible=0

Curve2d['EXTRAPOLATED_CURVE'].visible=0

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

Line[ALL].setVisible()

result = Point[259,15].computePointDistance(point=[Point[259]])

result = PointPropagated[257].computePointDistance(point=[Point[260]])

result = PointPropagated[257].computePointDistance(point=[Point[260]])

result = PointPropagated[259].computePointDistance(point=[Point[15]])

result = PointCoordinates[7].computePointDistance(point=[Point[259]])

result = PointCoordinates[15].computePointDistance(point=[Point[259]])

saveProject()

#! Mon Jun 08 13:38:37 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_DE_DETENTE'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

#! Thu Jun 11 13:28:01 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].removePilot(parameter=VariationParameter['MAGNET_ANGLE'])
Scenario['OPTIM_2'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.5,
                                                                                     maxValue=2.5,
                                                                                     stepNumber=51)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.5,
                                                                                 limitMax=2.5)]),
                 formula=['FluxCoil(COIL_PH_A)'])

Curve2d['EVOLUTIVECURVE2D_1'].visible=0

EvolutiveCurve2D(name='EvolutiveCurve2D_2',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.5,
                                                                                 limitMax=2.5)]),
                 formula=['TorqueElecMag(ROTOR)'])

VariationParameter['CURRENT'].referenceValue=5.65


DeleteAllResults(deletePostprocessingResults='yes')

#! Thu Jun 25 11:22:20 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Material['ST52_ROTOR_IRON'].volumicMass='7850'


Material['N35H_MAGNET'].volumicMass='7600'


Material['COPPER'].volumicMass='8960'


saveProject()

result = checkPhysic()

saveProject()

