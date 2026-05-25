#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER_MOT.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

result = LineArcPivotCoord[20].computeLengthLines()

result = LineArcPivotCoord[29].computeLengthLines()

result = Line[29,2,4].computeLengthLines()

result = PointCoordinates[7].computePointDistance(point=[Point[15]])

result = Line[28,3,6].computeLengthLines()

result = LineArcPivotCoord[28].computeLengthLines()

result = LineArcPivotCoord[3].computeLengthLines()

result = LineArcAngle[6].computeLengthLines()

result = Line[14,6].computeLengthLines()

exit()
