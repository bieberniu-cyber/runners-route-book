// cloudfunctions/import-seed-data/index.js — 把种子数据导入云数据库
// 集合：routes / segments / nodes / pois；数据文件 data-<routeId>.js（可多条路线，导出脚本自动生成）
// 重复执行：先删除同 routeId 旧数据再导入（幂等）
// 批量上限：云数据库单次 add 上限 100 条/请求，这里逐条 add 并做分批等待
const cloud = require('wx-server-sdk');
const fs = require('fs');
const path = require('path');

cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV });
const db = cloud.database();

// 扫描本目录下全部 data-*.js 种子文件（排除 index.js 自身）
function loadSeeds() {
  const dir = __dirname;
  return fs.readdirSync(dir)
    .filter((f) => /^data-.+\.js$/.test(f))
    .map((f) => require(path.join(dir, f)))
    .filter((s) => s && s.route && s.route.routeId);
}

const BATCH = 50; // 每批条数（云函数单次 add 上限 100，留余量）

async function addBatched(collection, rows) {
  let n = 0;
  for (let i = 0; i < rows.length; i += BATCH) {
    const slice = rows.slice(i, i + BATCH);
    for (const r of slice) {
      await collection.add({ data: r });
      n += 1;
    }
  }
  return n;
}

exports.main = async () => {
  const seeds = loadSeeds();
  const result = { files: seeds.length, routes: [] };

  for (const seed of seeds) {
    const routeId = seed.route.routeId;
    const r = { routeId, replaced: false, inserted: { routes: 0, segments: 0, nodes: 0, pois: 0 } };

    // 去重：删除旧数据
    const exist = await db.collection('routes').where({ routeId }).count();
    if (exist.total > 0) {
      await db.collection('routes').where({ routeId }).remove();
      await db.collection('segments').where({ routeId }).remove();
      await db.collection('nodes').where({ routeId }).remove();
      await db.collection('pois').where({ routeId }).remove();
      r.replaced = true;
    }

    // routes
    await db.collection('routes').add({ data: seed.route });
    r.inserted.routes = 1;

    // segments
    r.inserted.segments = await addBatched(db.collection('segments'), seed.segments);

    // nodes（补 routeId 字段，供小程序端 where 查询）
    const nodes = seed.nodes.map((n) => Object.assign({}, n, { routeId }));
    r.inserted.nodes = await addBatched(db.collection('nodes'), nodes);

    // pois（主题寻踪 POI 注册表；补 routeId）
    if (seed.pois && seed.pois.length) {
      const pois = seed.pois.map((p) => Object.assign({}, p, { routeId }));
      r.inserted.pois = await addBatched(db.collection('pois'), pois);
    }

    result.routes.push(r);
  }

  return result;
};
