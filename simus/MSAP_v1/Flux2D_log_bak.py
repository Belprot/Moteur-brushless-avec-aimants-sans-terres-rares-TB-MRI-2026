#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v1/MSAP_v1.0_A_THICKER.FLU')

printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mesh_ref_zoom.png',width=1500,height=1000)
printGraphicToFile(fileName='C:\Users\ricch\Desktop\TB\simus\pics\mesh_ref.png',width=1500,height=1500)
displayIsovalues()

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

result = LineArcPivotCoord[20].computeLengthLines()

result = LineArcPivotCoord[29,2].computeLengthLines()

result = LineSegment[14].computeLengthLines()

result = LineSegment[19].computeLengthLines()

result = Line[287,14].computeLengthLines()

result = LineSegment[8].computeLengthLines()

saveProject()

closeProject()

exit()
