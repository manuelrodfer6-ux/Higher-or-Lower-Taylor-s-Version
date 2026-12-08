window.CONFIG = {
  modes: {
    taylor: {title:"Taylor's Version", field:'streamsTaylorVersion', limits:[90,130,160,230,430], description:'Regrabaciones y canciones From The Vault.', icon:'✦'},
    original: {title:'Original Version', field:'streamsOriginal', limits:[70,170,280,400,770], description:'Las grabaciones originales del catálogo.', icon:'◉'},
    combined: {title:'Combined Version', field:'streamsCombined', limits:[130,220,310,430,750], description:'Original + Taylor’s Version, cuando existen.', icon:'∞'}
  },
  weights:[{max:2,p:[3,7,20,25,25,20]},{max:6,p:[8,17,30,25,12,8]},{max:10,p:[18,32,25,15,7,3]},{max:14,p:[35,40,13,7,3,2]},{max:19,p:[45,40,7,4,3,1]},{max:Infinity,p:[55,35,4,3,2,1]}],
  animation:{counter:420,reveal:1000,slide:230}
};
