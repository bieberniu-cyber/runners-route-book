// pages/index/index.js — 首页：路线列表 + 规划器入口
var { loadRouteList } = require('../../utils/data-source.js');

var TYPE_LABEL = {
  water_greenway: '滨水绿道',
  park_road: '公园道路',
  riverside: '滨江步道',
  track: '体育场环形道',
  greenway: '绿道'
};

Page({
  data: {
    routes: [],
    loading: true
  },

  onLoad() {
    this.load();
  },

  onShow() {
    // 从详情页返回时刷新列表（数据源徽标等）
    if (this.data.routes.length) this.load();
  },

  load() {
    loadRouteList()
      .then((list) => {
        this.setData({
          loading: false,
          routes: list.map((r) => ({
            routeId: r.routeId,
            name: r.name,
            typeLabel: TYPE_LABEL[r.routeType] || '绿道',
            totalKm: r.totalKm,
            ringKm: r.ringKm || 0,
            otherKm: r.binjiangKm || 0,
            ringLabel: r.routeType === 'riverside' ? '经典段（→徐浦大桥）' : '官方主体段',
            otherLabel: r.routeType === 'riverside' ? '南延伸段' : '衔接段',
            segCount: r.segCount,
            isLoop: r.isLoop !== false,
            startNodeName: r.startNodeName || ''
          }))
        });
      })
      .catch((e) => {
        console.error('[index] 路线列表加载失败', e);
        this.setData({ loading: false });
      });
  },

  onRouteTap(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: '/pages/route-detail/index?routeId=' + id });
  },

  onPlannerTap(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: '/pages/planner/index' + (id ? '?routeId=' + id : '') });
  },

  onCrossTap() {
    wx.navigateTo({ url: '/pages/cross/index' });
  },

  onChatTap() {
    wx.navigateTo({ url: '/pages/chat/index' });
  }
});
