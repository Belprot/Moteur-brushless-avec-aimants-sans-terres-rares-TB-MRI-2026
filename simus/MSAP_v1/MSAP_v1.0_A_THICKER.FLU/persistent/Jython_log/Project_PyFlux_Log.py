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

