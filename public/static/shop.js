const $ = (selector, root = document) => root.querySelector(selector);
const motion = matchMedia("(prefers-reduced-motion: reduce)");
const hero = $(".hero");
if (hero) {
  const stories = [
    [
      "Miền <i>gió</i>",
      "Những lớp vải nhẹ, những gam màu của đất.",
      "#collection",
    ],
    [
      "Dạo <i>phố</i>",
      "Điểm nhấn nhỏ cho những lần xuống phố.",
      "/?category=phu-kien#collection",
    ],
    [
      "Sắc <i>mộc</i>",
      "Trang phục thường ngày, dễ phối theo cách riêng.",
      "/?category=trang-phuc#collection",
    ],
  ];
  const scenes = [...hero.querySelectorAll(".scene")];
  const pause = $(".pause");
  let index = 0,
    timer,
    paused = motion.matches,
    visible = true;
  function schedule() {
    clearTimeout(timer);
    const play = visible && !paused && !document.hidden;
    $(".rail div").style.animationPlayState = play ? "running" : "paused";
    if (play) timer = setTimeout(() => move(1), 8500);
    pause.textContent = paused ? "▷" : "Ⅱ";
    pause.setAttribute(
      "aria-label",
      paused ? "Tiếp tục trình chiếu" : "Tạm dừng trình chiếu",
    );
  }
  function move(step) {
    index = (index + step + stories.length) % stories.length;
    hero.dataset.slide = index;
    const n = String(index + 1).padStart(2, "0");
    scenes.forEach((s, i) => {
      s.classList.toggle("visible", i === index);
      s.setAttribute("aria-hidden", i !== index);
    });
    $(".copy h1").innerHTML = stories[index][0];
    $(".copy p").textContent = stories[index][1];
    $(".copy a").href = stories[index][2];
    $(".eyebrow").textContent = "Mộc Studio  /  Bộ sưu tập " + n;
    $(".slides output").textContent = n;
    if (!motion.matches)
      $(".copy").animate(
        [
          { opacity: 0, transform: "translateY(16px)" },
          { opacity: 1, transform: "none" },
        ],
        { duration: 660 },
      );
    const fill = $(".rail div");
    fill.style.animation = "none";
    void fill.offsetWidth;
    fill.style.animation = "";
    schedule();
  }
  const [prev, next] = hero.querySelectorAll(".slides button");
  prev.onclick = () => move(-1);
  next.onclick = () => move(1);
  pause.onclick = () => {
    paused = !paused;
    pause.blur();
    schedule();
  };
  let start;
  hero.addEventListener(
    "touchstart",
    (e) => {
      start = e.touches[0];
    },
    { passive: true },
  );
  hero.addEventListener(
    "touchend",
    (e) => {
      const end = e.changedTouches[0],
        dx = end.clientX - start.clientX;
      if (
        Math.abs(dx) > 55 &&
        Math.abs(dx) > Math.abs(start.clientY - end.clientY)
      )
        move(dx < 0 ? 1 : -1);
    },
    { passive: true },
  );
  document.addEventListener("visibilitychange", schedule);
  hero.addEventListener("focusin", (e) => {
    if (e.target.matches(":focus-visible") && e.target !== pause) {
      paused = true;
      schedule();
    }
  });
  hero.addEventListener("focusout", () => setTimeout(schedule, 0));
  new IntersectionObserver(([e]) => {
    visible = e.isIntersecting;
    schedule();
  }).observe(hero);
  schedule();
}
