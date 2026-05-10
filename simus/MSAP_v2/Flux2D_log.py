#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

displayIsovalues()

DeleteAllResults(deletePostprocessingResults='yes')

Scenario['REFERENCEVALUES'].solve(projectName='C:/Users/ricch/Desktop/TB/simus/MSAP_v2/MSAP_v2.7.FLU')

displayIsovalues()

displayIsolines()

displayIsovalues()

displayIsolines()

displayIsovalues()

saveProject()

closeProject()

exit()
