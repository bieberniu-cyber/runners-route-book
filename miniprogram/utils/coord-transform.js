// miniprogram/utils/coord-transform.js — WGS-84 ↔ GCJ-02 坐标转换
//
// 为什么需要：
//   华为运动健康等导出的 GPX 是 WGS-84（GPS 原始坐标）；
//   小程序 <map>（腾讯地图底图）、高德、百度国内版均为 GCJ-02（火星坐标）。
//   两者在上海相差约 300~600m，直接混用会导致轨迹整体漂移、"点不在路上"。
//   本模块实现国测局标准算法；数据入库保留 WGS-84 原始值，客户端出口统一转换。
//
// 注意：转换不是幂等操作，请只对原始坐标执行一次（data-source.js 已保证）。

var PI = 3.1415926535897932384626;
var AXIS = 6378245.0;        // 克拉索夫斯基椭球长半轴
var OFFSET = 0.00669342162296594323; // 椭球面投影的偏心率平方

function outOfChina(lon, lat) {
  return lon < 72.004 || lon > 137.8347 || lat < 0.8293 || lat > 55.8271;
}

function transformLat(x, y) {
  var ret = -100.0 + 2.0 * x + 3.0 * y + 0.2 * y * y + 0.1 * x * y + 0.2 * Math.sqrt(Math.abs(x));
  ret += (20.0 * Math.sin(6.0 * x * PI) + 20.0 * Math.sin(2.0 * x * PI)) * 2.0 / 3.0;
  ret += (20.0 * Math.sin(y * PI) + 40.0 * Math.sin(y / 3.0 * PI)) * 2.0 / 3.0;
  ret += (160.0 * Math.sin(y / 12.0 * PI) + 320.0 * Math.sin(y * PI / 30.0)) * 2.0 / 3.0;
  return ret;
}

function transformLon(x, y) {
  var ret = 300.0 + x + 2.0 * y + 0.1 * x * x + 0.1 * x * y + 0.1 * Math.sqrt(Math.abs(x));
  ret += (20.0 * Math.sin(6.0 * x * PI) + 20.0 * Math.sin(2.0 * x * PI)) * 2.0 / 3.0;
  ret += (20.0 * Math.sin(x * PI) + 40.0 * Math.sin(x / 3.0 * PI)) * 2.0 / 3.0;
  ret += (150.0 * Math.sin(x / 12.0 * PI) + 300.0 * Math.sin(x / 30.0 * PI)) * 2.0 / 3.0;
  return ret;
}

function delta(lon, lat) {
  var dLat = transformLat(lon - 105.0, lat - 35.0);
  var dLon = transformLon(lon - 105.0, lat - 35.0);
  var radLat = (lat / 180.0) * PI;
  var magic = Math.sin(radLat);
  magic = 1 - OFFSET * magic * magic;
  var sqrtMagic = Math.sqrt(magic);
  dLat = (dLat * 180.0) / ((AXIS * (1 - OFFSET)) / (magic * sqrtMagic) * PI);
  dLon = (dLon * 180.0) / (AXIS / sqrtMagic * Math.cos(radLat) * PI);
  return [dLon, dLat];
}

// WGS-84(GPS) → GCJ-02(火星坐标，腾讯/高德地图)
function wgs84ToGcj02(lon, lat) {
  if (outOfChina(lon, lat)) return [lon, lat];
  var d = delta(lon, lat);
  return [lon + d[0], lat + d[1]];
}

// GCJ-02 → WGS-84（粗略逆转换，供校准参考）
function gcj02ToWgs84(lon, lat) {
  if (outOfChina(lon, lat)) return [lon, lat];
  var d = delta(lon, lat);
  return [lon - d[0], lat - d[1]];
}

module.exports = { wgs84ToGcj02: wgs84ToGcj02, gcj02ToWgs84: gcj02ToWgs84 };
