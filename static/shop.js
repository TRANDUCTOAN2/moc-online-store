const hero = document.querySelector('.hero');
document.querySelectorAll('.slides button').forEach(btn => btn.onclick = () => {
  const second = hero.dataset.slide === '0';
  hero.dataset.slide = second ? '1' : '0';
  hero.querySelector('output').textContent = second ? '02 / 02' : '01 / 02';
  hero.querySelector('h1').innerHTML = second ? 'Tủ đồ<br><i>tối giản</i>' : 'Nét riêng<br><i>mỗi ngày</i>';
  hero.querySelector('.eyebrow').textContent = second ? 'Trang phục' : 'Bộ sưu tập mới';
  hero.querySelector('.btn').href = second ? '/?category=trang-phuc#collection' : '#collection';
});
