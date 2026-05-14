#! Flux2D 25.0
loadProject('C:/Users/ricch/Desktop/TB/simus/MSAP_v2/aaa_gene_vide.FLU')

saveProjectAs('../MSAP_v1/MSAP_v1.0_A_GEN_OC.FLU')

MeshPoint['AIR'].value='2.5'


MeshPoint['AIR_ENCOCHE'].value='0.8'


MeshPoint['MAGNET'].value='0.7'


MeshPoint['ROTOR_IRON'].delete()
saveProject()

lastInstance = VariationParameterPilot(name='POS_INIT',
                        referenceValue=-3.0)

saveProject()

closeProject()

exit()
