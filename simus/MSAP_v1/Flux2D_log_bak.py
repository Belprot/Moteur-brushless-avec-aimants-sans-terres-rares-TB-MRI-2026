#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

result = PointCoordinates[15].computePointDistance(point=[Point[14]])

Material['N35H_MAGNET'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

Material['COGENT_M400_50A_50HZ'].displayMagneticProperty(minimumBoundH=0.0,
                        maximumBoundH=10000.0)

saveProject()

closeProject()

exit()
