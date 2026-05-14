#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A.FLU')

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

closeProject()

exit()
