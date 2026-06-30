#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\aaa.FLU\persistent\Jython_log\Project_PyFlux_Log_5.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue May 12 14:00:11 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa.FLU')

ParameterGeom['MANGNET_ANGLE'].name='MAGNET_ANGLE'


ParameterGeom['MANGNET_THICK'].name='MAGNET_THICK'


saveProject()

#! Wed May 13 12:14:38 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/old2/aaa.FLU')

saveProjectAs('../MSAP_v1/MSAP_v1.0_A.FLU')

#! Wed May 13 12:22:00 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

MeshPoint['AIR'].value='2.5'


MeshPoint['AIR_ENCOCHE'].value='0.8'


MeshPoint['MAGNET'].value='0.7'


MeshPoint['ROTOR_IRON'].delete()
meshLines()

meshFaces()

saveProject()

Scenario(name='COUPLE_FCT_COURANT',
         adaptive=InactivatedAdaptive())

startMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].addPilot(pilot=MultiValues(parameter=VariationParameter['CURRENT'],
                                                          intervals=[IntervalStepValue(minValue=0.0,
                                                                                       maxValue=30.0,
                                                                                       stepValue=30.0)]))

endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].printConfiguration(mode=-1)

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=30.0,
                                                                                          stepValue=1.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

VariationParameter['TURNS_NBR'].referenceValue=62.0


DeleteAllResults(deletePostprocessingResults='yes')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

CoilConductor['COIL_PH_A'].rmsModulus='CURRENT'


CoilConductor['COIL_PH_B'].rmsModulus='CURRENT'


CoilConductor['COIL_PH_C'].rmsModulus='current'


Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

displayIsovalues()

displayIsovalues()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=1.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=30.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

CoilConductor['COIL_PH_B'].rmsModulus='-CURRENT/2'


CoilConductor['COIL_PH_C'].rmsModulus='-CURRENT/2'


saveProject()

saveProject()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=50.0,
                                                                                          stepValue=1.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['COUPLE_FCT_COURANT'].pilots['CURRENT']=MultiValues(parameter=VariationParameter['CURRENT'],
                                                             intervals=[IntervalStepValue(minValue=0.0,
                                                                                          maxValue=100.0,
                                                                                          stepValue=1.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=89.0'])

selectCurrentStep(activeScenario=Scenario['COUPLE_FCT_COURANT'],
                  parameterValue=['CURRENT=8.0'])

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['CURRENT'],
                                                                                 limitMin=0.0,
                                                                                 limitMax=100.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Material(name='Cogent_M400_65A_50Hz : AC Curve 50 Hz - Magsoft 11-27-13', propertyBH=PropertyBhNonlinearSpline(splinePoints=[BHPoint(h=0.0, b=0.0), BHPoint(h=20.508588969306246, b=0.396891331237114), BHPoint(h=39.09449772274003, b=0.6151746886532488), BHPoint(h=78.18899544548006, b=0.8833955513064972), BHPoint(h=118.24483327615633, b=1.0367849745848638), BHPoint(h=168.31463056450167, b=1.1534146993851018), BHPoint(h=230.90187717493333, b=1.2434075798972999), BHPoint(h=309.1359354379729, b=1.313775923551437), BHPoint(h=406.9285082667724, b=1.3695380101754218), BHPoint(h=529.1692243027717, b=1.4143906449379766), BHPoint(h=681.9701193477708, b=1.451133389183978), BHPoint(h=872.9712381540198, b=1.4819478050000943), BHPoint(h=1111.722636661831, b=1.5085891307858559), BHPoint(h=1410.1618847965951, b=1.5325237881493516), BHPoint(h=1783.2109449650502, b=1.555033030653857), BHPoint(h=2249.522270175619, b=1.5772956772666007), BHPoint(h=2832.41142668883, b=1.6004589919382282), BHPoint(h=3561.0228723303435, b=1.6265562237531934), BHPoint(h=4471.787179382236, b=1.6569714754267881), BHPoint(h=5610.242563197101, b=1.691871873852756), BHPoint(h=7033.311792965682, b=1.731178128027367), BHPoint(h=8812.14833017641, b=1.774467923065422), BHPoint(h=11035.694001689817, b=1.8208835912525356), BHPoint(h=13815.126091081576, b=1.8690613593805896), BHPoint(h=17289.416202821278, b=1.9170996246251015), BHPoint(h=21632.278842495904, b=1.962577193527038), BHPoint(h=27060.857142089186, b=2.0026191372821627), BHPoint(h=33846.58001658079, b=2.0339914021927346), BHPoint(h=42328.73360969529, b=2.0531918554175914), BHPoint(h=46561.60697066483, b=2.0585110409593503)], equivalentHarmonicCurve=EquivalentBhUnmodified()), propertyJE=PropertyJeLinear(rho='4.4E-7'), volumicMass='7650')

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Material['COGENT_M400_65A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Material['COGENT_M400_65A_50HZ'].delete()
Curve2d['PROPMAG_COGENT_M400_50A_50HZ_1'].visible=0

Curve2d['PROPMAG_COGENT_M400_65A_50HZ_1'].visible=0

saveProject()

#! Thu May 14 08:54:24 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

CoilConductor['COIL_PH_B'].rmsModulus='current'


CoilConductor['COIL_PH_C'].rmsModulus='current'


saveProject()

cleanInvalidPaths()

cleanInvalidPaths()

CompoundPath['AIR_GAP_PATH'].paths=[Path['PATH_2']]


cleanInvalidPaths()

Scenario(name='REFERENCEVALUES_6')

Scenario['REFERENCEVALUES_6'].adaptive = InactivatedAdaptive()

Scenario['REFERENCEVALUES_6'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

SpatialCurve(name='SpatialCurve_1',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_1'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=50,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

saveProject()

#! Thu May 14 14:04:01 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

startMacroTransaction()
Scenario['ROT'].name='COUPLE_RELUCTANT'
endMacroTransaction()

Scenario['COUPLE_RELUCTANT'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

saveProjectAs('MSAP_v1.0_A_THICKER.FLU')

deleteMesh()

ParameterGeom['TOOTH_THICK'].expression='8'


ParameterGeom['TOOTH_TIP_LEN'].expression='3.2'


ParameterGeom['TOOTH_TIP_LEN'].name='TOOTH_TIP_LEN : 2.7 initial'


ParameterGeom['TOOTH_THICK'].name='TOOTH_THICK : 7 initial'


saveProject()

saveProject()

startMacroTransaction()
Scenario['COUPLE_RELUCTANT'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                                intervals=[IntervalStepNumber(minValue=-6.0,
                                                                                              maxValue=6.0,
                                                                                              stepNumber=101)])
endMacroTransaction()

meshLines()

meshFaces()

Scenario['COUPLE_RELUCTANT'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

displayIsovalues()

selectCurrentStep(activeScenario=Scenario['COUPLE_RELUCTANT'],
                  parameterValue=['ANGPOS_ROTOR=0.0'])

displayIsolines()

displayIsovalues()

displayIsolines()

EvolutiveCurve2D(name='EvolutiveCurve2D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-6.0,
                                                                                 limitMax=6.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

startMacroTransaction()
Scenario['OPTIM_1'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                     maxValue=3.0,
                                                                                     stepNumber=51)])
Scenario['OPTIM_1'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=25.0,
                                                                                    maxValue=35.0,
                                                                                    stepValue=1.0)])
endMacroTransaction()

Scenario['COUPLE_FCT_COURANT'].deleteAllResults()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['OPTIM_1'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=25.0,
                                                                                 limitMax=35.0),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=31.5,
                                                                                    maxValue=32.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

startMacroTransaction()
Scenario['OPTIM_2'].pilots['ANGPOS_ROTOR']=MultiValues(parameter=VariationParameter['ANGPOS_ROTOR'],
                                                       intervals=[IntervalStepNumber(minValue=-3.0,
                                                                                     maxValue=3.0,
                                                                                     stepNumber=51)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=32.5,
                                                                                    maxValue=33.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

startMacroTransaction()
Scenario['OPTIM_2'].pilots['MAGNET_ANGLE']=MultiValues(parameter=VariationParameter['MAGNET_ANGLE'],
                                                       intervals=[IntervalStepValue(minValue=31.5,
                                                                                    maxValue=33.5,
                                                                                    stepValue=0.25)])
endMacroTransaction()

Scenario['OPTIM_2'].solve(projectName='MSAP_v1.0_A_THICKER.FLU')

saveProject()

EvolutiveCurve3D(name='EvolutiveCurve3D_1',
                 evolutivePath=EvolutivePath(parameterSet=[SetParameterYVariable(paramEvol=VariationParameter['MAGNET_ANGLE'],
                                                                                 limitMin=31.5,
                                                                                 limitMax=33.5),
                                                           SetParameterXVariable(paramEvol=VariationParameter['ANGPOS_ROTOR'],
                                                                                 limitMin=-3.0,
                                                                                 limitMax=3.0)]),
                 formula=['TorqueElecMag(ROTOR)'])

saveProject()

Curve3d['EVOLUTIVECURVE3D_1'].visible=0

saveProject()

