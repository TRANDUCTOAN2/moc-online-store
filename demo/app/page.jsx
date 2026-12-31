"use client";
import { useState, useEffect, useRef } from "react";
import Script from "next/script";
import {
  ShoppingBag,
  Search,
  ArrowRight,
  ArrowLeft,
  Check,
  Heart,
} from "lucide-react";
import { motion, MotionConfig } from "framer-motion";

const categories = ["Tất cả", "Trang phục", "Phụ kiện", "Giày"];
const products = [
  [11, "Áo trench coat màu kem", 1490, 1],
  [12, "Túi bán nguyệt cacao", 790, 2],
  [13, "Đầm dài espresso", 980, 1],
  [14, "Khăn lụa ngà", 360, 2],
  [0, "Áo thun trắng", 190, 1],
  [1, "Túi đeo vai đen", 590, 2],
  [2, "Giày thể thao đỏ", 890, 3],
  [3, "Đồng hồ tối giản", 460, 2],
  [4, "Áo khoác da", 990, 1],
  [5, "Áo thun đỏ", 210, 1],
  [6, "Bộ phối mùa hè", 530, 1],
  [7, "Quần denim", 420, 1],
  [9, "Áo xanh", 120, 1],
  [10, "Áo thun họa tiết", 240, 1],
].map(([id, name, price, category]) => ({
  id,
  name,
  price: price * 1000,
  category,
  stock: id === 7 ? 0 : 3,
  image: "/static/demo/" + id + ".jpg",
}));
const money = (n) => n.toLocaleString("vi-VN") + " ₫";
function Hero({ show }) {
  return (
    <div className="hero" data-slide="0">
      {["meadow.webp", "campaign.jpg", "studio.jpg"].map((pic, i) => (
        <div className={"scene " + (i ? "" : "visible")} key={pic}>
          <img alt="" src={"/static/" + pic} />
        </div>
      ))}
      <div className="copy">
        <div className="eyebrow">Mộc Studio / Bộ sưu tập 01</div>
        <h1>
          Miền <i>gió</i>
        </h1>
        <p>Những lớp vải nhẹ, những gam màu của đất.</p>
        <a className="btn" href="#collection">
          Khám phá bộ sưu tập <ArrowRight />
        </a>
      </div>
      <div className="slides">
        <button aria-label="Ảnh trước">
          <ArrowLeft />
        </button>
        <output>01</output>
        <div className="rail">
          <div />
        </div>
        03
        <button aria-label="Ảnh tiếp theo">
          <ArrowRight />
        </button>
        <button className="pause" aria-label="Tạm dừng">
          Ⅱ
        </button>
      </div>
      <button className="pin" onClick={() => show(products[0])}>
        <b>＋</b> Xem áo khoác
      </button>
    </div>
  );
}
export default function Page() {
  const [cart, C] = useState({}),
    [saved, S] = useState([]),
    [cat, K] = useState(0),
    [query, Q] = useState(""),
    [sort, O] = useState(""),
    [stage, D] = useState(""),
    [item, I] = useState(products[0]),
    [qty, N] = useState(1),
    [order, R] = useState(null),
    [fav, F] = useState(false);
  const dialog = useRef();
  useEffect(() => {
    const data = JSON.parse(localStorage.getItem("moc-v1") || "{}");
    C(data.cart || {});
    S(data.saved || []);
    R(data.order || null);
    K(
      ["", "trang-phuc", "phu-kien", "giay"].indexOf(
        new URLSearchParams(location.search).get("category"),
      ) > 0
        ? ["", "trang-phuc", "phu-kien", "giay"].indexOf(
            new URLSearchParams(location.search).get("category"),
          )
        : 0,
    );
  }, []);
  function save(value) {
    localStorage.setItem(
      "moc-v1",
      JSON.stringify({ cart, saved, order, ...value }),
    );
  }
  function update(next) {
    C(next);
    save({ cart: next });
  }
  function heart(id) {
    const next = saved.includes(id)
      ? saved.filter((x) => x !== id)
      : [...saved, id];
    S(next);
    save({ saved: next });
  }
  function open(s) {
    D(s);
    dialog.current.showModal();
    dialog.current.scrollTop = 0;
  }
  function show(p) {
    I(p);
    N(1);
    open("Xem nhanh");
  }
  function filter(i, f = false) {
    K(i);
    F(f);
    Q("");
    document.getElementById("collection").scrollIntoView();
  }
  const visible = products
    .filter(
      (p) =>
        (!fav || saved.includes(p.id)) &&
        (!cat || p.category === cat) &&
        p.name.toLowerCase().includes(query.trim().toLowerCase("vi")),
    )
    .sort((a, b) =>
      sort === "asc"
        ? a.price - b.price
        : sort === "desc"
          ? b.price - a.price
          : 0,
    );
  const lines = products.filter((p) => cart[p.id] > 0),
    count = lines.reduce((a, p) => a + cart[p.id], 0),
    total =
      lines.reduce((a, p) => a + p.price * cart[p.id], 0) + (count ? 25000 : 0);
  const remaining = item.stock - (cart[item.id] || 0);
  function confirm(e) {
    e.preventDefault();
    const next = {
      id: crypto.randomUUID().slice(0, 8).toUpperCase(),
      total,
      lines: lines.map((p) => p.name + " × " + cart[p.id]),
    };
    save({ cart: {}, order: next });
    R(next);
    C({});
    open("Đơn thử");
  }
  return (
    <MotionConfig reducedMotion="user">
      <Script src="/static/shop.js" strategy="afterInteractive" />
      <div className="notice">
        Bản trải nghiệm · Không giao hàng · Chỉ nhập dữ liệu giả
      </div>
      <header>
        <nav>
          <a className="logo" href="/">
            MỘC
          </a>
          <div className="links">
            {categories.map((c, i) => (
              <a key={c} href="#collection" onClick={() => filter(i)}>
                {i ? c : "Bộ sưu tập"}
              </a>
            ))}
          </div>
          <div className="tools">
            <form
              className="search"
              onSubmit={(e) => {
                e.preventDefault();
                location.hash = "collection";
                document.querySelector("#collection").scrollIntoView();
              }}
            >
              <Search />
              <input
                type="search"
                aria-label="Tìm sản phẩm"
                placeholder="Tìm sản phẩm"
                value={query}
                onChange={(e) => {
                  Q(e.target.value);
                  K(0);
                  F(false);
                }}
              />
            </form>
            <button
              className="icon"
              aria-label="Yêu thích"
              onClick={() => filter(0, !fav)}
            >
              <Heart fill={saved.length ? "currentColor" : "none"} />
            </button>
            <button className="bag icon" onClick={() => open("Giỏ hàng")}>
              <ShoppingBag />
              <span>Giỏ hàng</span>
              <b>{count}</b>
            </button>
          </div>
        </nav>
      </header>
      <main>
        <Hero show={show} />
        <div id="collection">
          <div className="bar">
            <h2>
              {fav ? "Yêu thích" : "Bộ sưu tập"} <sup>{visible.length}</sup>
            </h2>
            <select aria-label="Sắp xếp" onChange={(e) => O(e.target.value)}>
              <option value="">Sắp xếp</option>
              <option value="asc">Giá tăng dần</option>
              <option value="desc">Giá giảm dần</option>
            </select>
          </div>
          <div className="filters">
            {categories.map((c, i) => (
              <a
                key={c}
                href="#collection"
                className={cat === i ? "active" : ""}
                onClick={() => filter(i)}
              >
                {c}
              </a>
            ))}
          </div>
          {!visible.length && (
            <button onClick={() => filter(0)}>Xem tất cả sản phẩm</button>
          )}
          <div className="grid">
            {visible.map((p) => (
              <motion.div
                layout
                key={p.id}
                className="tile"
                initial={{ opacity: 0, y: 12 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
              >
                <button className="product icon" onClick={() => show(p)}>
                  <div className="photo">
                    <img src={p.image} alt={p.name} />
                    {!p.stock && <em>Hết hàng</em>}
                    <span>Xem nhanh ↗</span>
                  </div>
                  <h3>{p.name}</h3>
                  <div className="price">{money(p.price)}</div>
                </button>
                <button
                  className="quick"
                  aria-label={"Yêu thích " + p.name}
                  aria-pressed={saved.includes(p.id)}
                  onClick={() => heart(p.id)}
                >
                  <Heart
                    fill={saved.includes(p.id) ? "currentColor" : "none"}
                  />
                </button>
              </motion.div>
            ))}
          </div>
        </div>
      </main>
      <footer>
        <a className="logo" href="/">
          MỘC
        </a>
        {order && <button onClick={() => open("Đơn thử")}>Đơn gần nhất</button>}
        <a href="#collection">Bộ sưu tập</a>
      </footer>
      <dialog
        id="drawer"
        ref={dialog}
        aria-label={stage}
        onClick={(e) => {
          if (e.clientX < dialog.current.getBoundingClientRect().left)
            dialog.current.close();
        }}
      >
        <div className="drawer-head">
          {stage}
          <button
            className="close"
            aria-label="Đóng"
            onClick={() => dialog.current.close()}
          >
            ×
          </button>
        </div>
        {stage === "Xem nhanh" && (
          <>
            <img className="preview" src={item.image} alt={item.name} />
            <h2>{item.name}</h2>
            <p>
              {money(item.price)} · Còn {remaining} sản phẩm
            </p>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                update({ ...cart, [item.id]: (cart[item.id] || 0) + qty });
                open("Giỏ hàng");
              }}
            >
              <div className="quantity">
                <button type="button" onClick={() => N(Math.max(1, qty - 1))}>
                  −
                </button>
                {qty}
                <button
                  type="button"
                  onClick={() => N(Math.min(qty + 1, Math.max(1, remaining)))}
                >
                  +
                </button>
              </div>
              <button type="submit" disabled={!remaining}>
                Thêm vào giỏ
              </button>
            </form>
          </>
        )}
        {["Giỏ hàng", "Thanh toán"].includes(stage) && (
          <>
            {lines.map((p) => (
              <div className="line" key={p.id}>
                <img src={p.image} alt="" />
                <div>
                  {p.name}
                  <br />
                  {money(p.price)} × {cart[p.id]}
                  {stage === "Giỏ hàng" && (
                    <div>
                      {[-1, 1].map((d) => (
                        <button
                          key={d}
                          disabled={cart[p.id] + d > p.stock}
                          onClick={() =>
                            update({ ...cart, [p.id]: cart[p.id] + d })
                          }
                        >
                          {d === 1 ? "+" : cart[p.id] === 1 ? "Xóa" : "−"}
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}
            {count > 0 ? (
              <>
                <p>Phí giao hàng 25.000 ₫</p>
                <h2>{money(total)}</h2>
                {stage === "Giỏ hàng" ? (
                  <button onClick={() => open("Thanh toán")}>Đặt hàng</button>
                ) : (
                  <form className="buyer" onSubmit={confirm}>
                    <p>Đơn thử · Không nhập thông tin thật</p>
                    <label>
                      Tên người nhận
                      <input required pattern=".*\S.*" />
                    </label>
                    <label>
                      Điện thoại
                      <input required pattern="0[0-9]{9}" type="tel" />
                    </label>
                    <label>
                      Địa chỉ
                      <input required pattern=".*\S.*" />
                    </label>
                    <button type="submit">Xác nhận COD</button>
                  </form>
                )}
              </>
            ) : (
              <p>Giỏ hàng trống</p>
            )}
          </>
        )}
        {stage === "Đơn thử" && order && (
          <>
            <Check />
            <h2>Đã tạo đơn thử</h2>
            <p>#{order.id}</p>
            {order.lines.map((l) => (
              <p key={l}>{l}</p>
            ))}
            <strong>{money(order.total)}</strong>
            <p>Đơn chỉ lưu trên trình duyệt này.</p>
          </>
        )}
      </dialog>
    </MotionConfig>
  );
}
