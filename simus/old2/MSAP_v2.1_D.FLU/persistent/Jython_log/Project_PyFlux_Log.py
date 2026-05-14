#! Flux2D 25.0


# Your project log file has become too 
# large and it is unsafe to open in Flux.
# It has been archived as C:\Users\ricch\Desktop\TB\simus\MSAP_v2\MSAP_v2.1_D.FLU\persistent\Jython_log\Project_PyFlux_Log_4.py.
# If needed, consider opening it in a high 
# performance dedicated editor.

#! Tue May 12 08:16:50 CEST 2026 loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.1_D.FLU')

SpatialCurve(name='SpatialCurve_2',
             compoundPath=CompoundPath['AIR_GAP_PATH'],
             formula=['B*N'])

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_2'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=30,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

Curve2d['SPECTRUM'].visible=0

displayIsolines()

displayIsolines()

Curve2d['SPATIALCURVE_1'].visible=0

result = SpectrumAnalysis(curve=Curve2d['SPATIALCURVE_2'],
                 component='B*N',
                 cycle=FullCycle(),
                 numberHarmonics=100,
                 computeDCComponent=NonContinue(),
                 scaleDecibel=FirstHarmonic(firstHarmonicValue=100.0),
                 nameRebuiltCurve='Extrapolated_curve',
                 nameFourierTransform='Spectrum')

lastInstance = IsovalueSpatialGroup(name='ISOVAL_1',
                     formula='B',
                     forceVisibility='yes',
                     smoothValues='yes',
                     group=[Groupspatial['2_NO_VACUUM']])

DeleteAllResults(deletePostprocessingResults='yes')

Material['N35H_MAGNET'].propertyBH=PropertyBhMagnetOneDirection(br='1.17',
                                                                mur='1.0826')


Scenario(name='REFERENCEVALUES_1')

Scenario['REFERENCEVALUES_1'].adaptive = InactivatedAdaptive()

