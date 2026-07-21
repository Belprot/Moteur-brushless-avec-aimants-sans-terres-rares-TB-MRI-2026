#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/mot_ref/mot_ref_ndfeb_3mm_v1.FLU')

DeleteAllResults(deletePostprocessingResults='yes')

exportDXF(fileName='../../documentation_produite/mot_ref_ndfeb')

closeProject()

exit()
