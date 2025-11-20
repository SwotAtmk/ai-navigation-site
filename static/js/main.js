document.addEventListener('DOMContentLoaded', function () {
    initStarfield();
    initInteractions();
});

/**
 * 初始化星空粒子系统
 */
function initStarfield() {
    const canvas = document.getElementById('starfield');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    let width, height;
    let stars = [];
    let mouse = { x: -1000, y: -1000 };

    // 配置参数
    const config = {
        starCount: 150,
        connectionDistance: 120,
        mouseDistance: 200,
        starColor: 'rgba(255, 255, 255, 0.8)',
        lineColor: 'rgba(0, 240, 255, 0.2)',
        mouseGlowColor: 'rgba(188, 19, 254, 0.15)'
    };

    // 调整画布大小
    function resize() {
        width = window.innerWidth;
        height = window.innerHeight;
        canvas.width = width;
        canvas.height = height;
        initStars();
    }

    // 初始化星星
    function initStars() {
        stars = [];
        for (let i = 0; i < config.starCount; i++) {
            stars.push({
                x: Math.random() * width,
                y: Math.random() * height,
                vx: (Math.random() - 0.5) * 0.5,
                vy: (Math.random() - 0.5) * 0.5,
                size: Math.random() * 2 + 0.5,
                color: Math.random() > 0.8 ? '#00f0ff' : (Math.random() > 0.8 ? '#bc13fe' : '#ffffff')
            });
        }
    }

    // 绘制每一帧
    function draw() {
        ctx.clearRect(0, 0, width, height);

        // 绘制鼠标光晕
        const gradient = ctx.createRadialGradient(mouse.x, mouse.y, 0, mouse.x, mouse.y, config.mouseDistance);
        gradient.addColorStop(0, config.mouseGlowColor);
        gradient.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = gradient;
        ctx.beginPath();
        ctx.arc(mouse.x, mouse.y, config.mouseDistance, 0, Math.PI * 2);
        ctx.fill();

        // 更新和绘制星星
        stars.forEach((star, index) => {
            // 移动
            star.x += star.vx;
            star.y += star.vy;

            // 边界反弹
            if (star.x < 0 || star.x > width) star.vx *= -1;
            if (star.y < 0 || star.y > height) star.vy *= -1;

            // 鼠标交互：靠近鼠标时加速并变大
            const dx = mouse.x - star.x;
            const dy = mouse.y - star.y;
            const dist = Math.sqrt(dx * dx + dy * dy);

            if (dist < config.mouseDistance) {
                const force = (config.mouseDistance - dist) / config.mouseDistance;
                star.x -= dx * force * 0.03;
                star.y -= dy * force * 0.03;
            }

            // 绘制星星
            ctx.fillStyle = star.color;
            ctx.beginPath();
            ctx.arc(star.x, star.y, star.size, 0, Math.PI * 2);
            ctx.fill();

            // 连线效果
            for (let j = index + 1; j < stars.length; j++) {
                const star2 = stars[j];
                const dx2 = star.x - star2.x;
                const dy2 = star.y - star2.y;
                const dist2 = Math.sqrt(dx2 * dx2 + dy2 * dy2);

                if (dist2 < config.connectionDistance) {
                    ctx.strokeStyle = config.lineColor;
                    ctx.lineWidth = 1 - dist2 / config.connectionDistance;
                    ctx.beginPath();
                    ctx.moveTo(star.x, star.y);
                    ctx.lineTo(star2.x, star2.y);
                    ctx.stroke();
                }
            }

            // 鼠标连线
            if (dist < config.mouseDistance) {
                ctx.strokeStyle = 'rgba(188, 19, 254, ' + (1 - dist / config.mouseDistance) * 0.5 + ')';
                ctx.lineWidth = 1;
                ctx.beginPath();
                ctx.moveTo(star.x, star.y);
                ctx.lineTo(mouse.x, mouse.y);
                ctx.stroke();
            }
        });

        requestAnimationFrame(draw);
    }

    // 事件监听
    window.addEventListener('resize', resize);
    window.addEventListener('mousemove', e => {
        mouse.x = e.clientX;
        mouse.y = e.clientY;
    });
    window.addEventListener('mouseout', () => {
        mouse.x = -1000;
        mouse.y = -1000;
    });

    // 启动
    resize();
    draw();
}

/**
 * 初始化其他交互效果
 */
function initInteractions() {
    // 搜索框焦点特效
    const searchInputs = document.querySelectorAll('input[type="search"]');
    searchInputs.forEach(input => {
        input.addEventListener('focus', () => {
            input.parentElement.style.transform = 'scale(1.02)';
        });
        input.addEventListener('blur', () => {
            input.parentElement.style.transform = 'scale(1)';
        });
    });

    // 卡片3D倾斜效果
    const cards = document.querySelectorAll('.tool-card, .category-card');
    cards.forEach(card => {
        card.addEventListener('mousemove', function (e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = ((y - centerY) / centerY) * -5; // 最大旋转5度
            const rotateY = ((x - centerX) / centerX) * 5;

            this.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale(1.02)`;
        });

        card.addEventListener('mouseleave', function () {
            this.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) scale(1)';
        });
    });
}
