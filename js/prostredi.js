// Nálady: barvy, světla, obloha a poletující částice pro studia, místa přehlídek a domov
const S1 = ['#fff0dc', 2.5, [-3.2, 6.5, 5.5]];
// nebe: [nahoře, dole], slunce: [barva, síla, směr], okoli = síla odrazů, mlha: [od, do], body: bodová světla [barva, síla, x, y, z, dosah]
export const MISTA = {
  skola: { nebe: ['#7fc0ee', '#e9f4fb'], slunce: ['#fff0d4', 3.0, [-4.5, 7, 6]], okoli: .62, mlha: [16, 46], mraky: 6, barvy: { zed: ['#c97560', 'cihly', '#ead4c6'], zem: ['#a9cf86', 'trava', '#83b768'], cesta: ['#e9dac6', 'dlazba', '#dac7ad', 1.2] } },
  maturita: { nebe: ['#2a2348', '#5a3f5c'], slunce: ['#ffe6bf', 1.9, [-2.5, 7, 6]], okoli: .55, zar: .75, tepla: 1, barvy: { zed: ['#f1d8c6', 'omitka', '#e4c0aa'], zem: ['#e2c398', 'parkety', '#b98a58'], latka: '#8f1f3c' }, body: [['#ffcf8a', 9, -2.4, 3, -1.2, 8], ['#ffcf8a', 9, 2.4, 3, -1.2, 8]], castice: ['jiskry', 60] },
  vecirek: { nebe: ['#1c1238', '#33204f'], reflektor: 46, slunce: ['#ffd9f0', 1.7, [-2, 7, 6]], okoli: .42, zar: .95, disko: 1, barvy: { zem: ['#43316b', 'dlazba', '#2f2150', 1.5] }, body: [['#ff4fa0', 16, -2.6, 3, -.8, 8], ['#38c8ff', 16, 2.6, 3, -.8, 8]], kuzely: ['#ff5fa2', '#7a5cff', '#35d0ff', '#ffb03a'], castice: ['konfety', 90] },
  piknik: { nebe: ['#79c4f2', '#eaf7ea'], slunce: ['#fff1cc', 3.2, [-4, 7, 5]], okoli: .64, mlha: [16, 44], mraky: 7, barvy: { zem: ['#a6d57e', 'trava', '#82bf62'], cesta: ['#eedcae', 'omitka', '#dcc48e'], deka: ['#fff6ea', 'dlazba', '#e4566c', 4.2] }, castice: ['pyl', 50] },
  pohovor: { nebe: ['#8dbde6', '#eaf2f8'], slunce: ['#fff4e2', 2.5, [-4, 6, 6]], okoli: .66, mlha: [20, 48], barvy: { zem: ['#dccbb2', 'parkety', '#c4a981'], zed: ['#eef1f4', 'omitka', '#dce3e9'] } },
  podzim: { nebe: ['#8fb8d8', '#fbe6c6'], slunce: ['#ffd49a', 3.2, [-5, 5, 5]], okoli: .55, mlha: [13, 40], mraky: 4, tepla: 1, barvy: { zem: ['#b9b45c', 'trava', '#cf9440'], cesta: ['#dcc7a4', 'dlazba', '#c6ab82', 1.3] }, castice: ['listi', 70] },
  rande: { nebe: ['#5a5fa8', '#ffb98c'], slunce: ['#ffc48f', 2.3, [-5, 5, 6]], okoli: .5, mlha: [14, 40], zar: .7, tepla: 1, barvy: { zem: ['#c9b5a4', 'dlazba', '#b29a88', 1.6] }, body: [['#ffc27a', 8, -1.75, 2.6, -2.6, 7], ['#ffc27a', 8, 1.75, 2.6, -2.6, 7]] },
  trhy: { nebe: ['#1d2b58', '#7d7fb0'], slunce: ['#cfdcff', 1.55, [-3, 7, 6]], okoli: .55, mlha: [13, 38], zar: .85, hvezdy: 1, barvy: { zem: ['#e8eff8', 'omitka', '#c9d8ea'], cesta: ['#b7b2b6', 'dlazba', '#a09aa2', 1.6] }, body: [['#ffb866', 12, -2.5, 2, -1.7, 6], ['#ffb866', 12, 2.5, 2, -1.7, 6], ['#ffd9a0', 9, 0, 3, -2.4, 7]], castice: ['snih', 420] },
  sport: { nebe: ['#a9d6ee', '#f2f7f4'], slunce: ['#fff6e6', 2.5, [-3, 7, 6]], okoli: .7, barvy: { zed: ['#f4efe8', 'omitka', '#e4dcd2'], zem: '#dcae7c', pruh: '#ef7690' } },
  pyzamo: { nebe: ['#2a2656', '#5b4a86'], slunce: ['#ffdcc0', 1.7, [-2.5, 6, 6]], okoli: .5, zar: .8, tepla: 1, barvy: { zed: ['#b9a8e4', 'hvezdy', '#e7dcfa', .26], zem: '#c99468', latka: '#f7b6c4' }, body: [['#ffc98a', 8, -2.9, 1.4, -1.4, 5], ['#ffc98a', 8, 2.2, 2.6, -1.4, 6]], castice: ['jiskry', 30] },
  svatba: { nebe: ['#8cc8f0', '#fdeeea'], slunce: ['#fff0d6', 2.9, [-4.5, 7, 5.5]], okoli: .64, mlha: [16, 44], mraky: 5, barvy: { zem: ['#aed88e', 'trava', '#8cc672'] }, castice: ['platky', 60] },
  pariz: { nebe: ['#8a9fd6', '#ffd9b8'], slunce: ['#ffe0b4', 2.7, [-5, 5.5, 6]], okoli: .56, mlha: [18, 60], mraky: 4, zar: .6, tepla: 1, barvy: { zem: ['#d8cdbd', 'dlazba', '#c4b6a2', 1.6] }, body: [['#ffcf90', 6, -1.9, 2.8, -2.9, 6], ['#ffcf90', 6, 1.9, 2.8, -2.9, 6]] },
  plaz: { nebe: ['#58baf0', '#dff5fb'], slunce: ['#fff2d0', 3.4, [-4, 8, 5]], okoli: .7, mlha: [26, 70], mraky: 6, barvy: { zem: ['#f3deae', 'omitka', '#e5c98c'], more: ['#4cc0ce', 'omitka', '#2f9fbc'] } },
  koncert: { nebe: ['#130f2c', '#3d2a5e'], reflektor: 46, slunce: ['#d8d0ff', 1.5, [-2.5, 7, 6]], okoli: .42, zar: .95, hvezdy: 1, disko: 1, barvy: { zem: ['#3c5a48', 'trava', '#2c4437'] }, body: [['#ff4f7a', 20, -2.8, 3.4, -1.4, 9], ['#6a5cff', 20, 2.8, 3.4, -1.4, 9]], kuzely: ['#ff4f7a', '#7a5cff', '#35c8ff', '#ffb03a', '#ff4f7a'], castice: ['jiskry', 70] },
};
// studia: model, výška stupínku, nálada
export const STUDIA = [
  { model: 'studio_1', y: .088, slunce: ['#ffe2bd', 2.1, [-2.2, 4.6, 4.6]], okoli: .50, zar: .8, barvy: { zed: ['#a89f98', 'cihly', '#877e78'], zem: ['#98918b', 'omitka', '#7a736e'] }, body: [['#ffbf70', 7, 0, 2.5, -.3, 6]], pozadi: '#6f6762', castice: ['prach', 60] },
  { model: 'studio_2', y: .113, slunce: ['#fff0da', 2.2, [-3, 4.8, 4.6]], okoli: .56, zar: .5, barvy: { zed: ['#fbe3c6', 'svisle', '#f6d5b0', 1.4], zem: '#d3a06c' }, body: [['#ffd29a', 3, .75, 1.6, -1.2, 4]], pozadi: '#f1d3b0' },
  { model: 'dressroom', y: .13, slunce: ['#fff0dc', 2.3, [-2.6, 5.2, 5]], okoli: .60, zar: .5, barvy: {}, pozadi: '#fbe6ea' },
  { model: 'studio_4', y: .172, slunce: ['#fff4e0', 2.4, [-3.4, 5.0, 4.6]], okoli: .60, zar: .6, barvy: { zed: ['#cfdfe0', 'omitka', '#bdd1d3'], zem: ['#dcb88c', 'parkety', '#b88b5c', 1.2] }, body: [['#ffe0b0', 5, 0, 2.6, 0, 6]], pozadi: '#d5e4e6' },
  { model: 'studio_5', y: .187, slunce: ['#ffeccc', 2.3, [-2.8, 5.4, 5]], okoli: .60, zar: .75, barvy: { zed: ['#f3e0d6', 'omitka', '#e8ccbf'], zem: ['#f8f1ea', 'dlazba', '#e4d2c4', 1.3], latka: '#96203f' }, body: [['#ffd79a', 6, 0, 3.4, .9, 7]], pozadi: '#ecd6ca', castice: ['jiskry', 26] },
];
