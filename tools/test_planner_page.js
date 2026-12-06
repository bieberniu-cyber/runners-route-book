var ROOT = 'C:/Users/biebe/WorkBuddy/跑者路书/';
global.wx = {
  showToast: function(o){ console.log('   [toast]', o.title); },
  showModal: function(o){ console.log('   [modal]', o.title, '|', o.content); },
  getStorageSync: function(){ return []; },
  setStorageSync: function(){},
  cloud: undefined,
};
global.getApp = function(){ return { globalData: { cloudEnv: '' } }; };
var pageObj = null;
global.Page = function(o){ pageObj = o; };
require(ROOT + 'miniprogram/pages/planner/index.js');
pageObj.setData = function(patch){ Object.assign(this.data, patch); };
pageObj.data = JSON.parse(JSON.stringify(pageObj.data));
pageObj.onLoad({ routeId: 'nanpu_ring' });
setTimeout(function(){
  console.log('loaded ready=', pageObj.data.ready, 'ringTotal=', pageObj.data.ringTotal);
  ['5','8','10','15','21'].forEach(function(t){
    pageObj.data.target = parseFloat(t);
    pageObj.onGenerate();
  });
  setTimeout(function(){
    console.log('最终 target=', pageObj.data.target, '候选数=', pageObj.data.results ? pageObj.data.results.candidates.length : 'null');
    if (pageObj.data.results && pageObj.data.results.candidates[0]) {
      var c = pageObj.data.results.candidates[0];
      console.log('候选首项:', c.effKm + 'km', c.kind, c.fromName, '->', c.toName);
    }
    pageObj.data.startName = '不存在的起点';
    pageObj.onGenerate();
    pageObj.data.startName = '世纪公园';
    pageObj.onGenerate();
    setTimeout(function(){ console.log('起点=世纪公园 候选数=', pageObj.data.results.candidates.length); }, 300);
  }, 900);
}, 900);
