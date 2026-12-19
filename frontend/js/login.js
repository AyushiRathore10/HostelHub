const API = 'http://127.0.0.1:8000';

// Role cards click handling
const adminCard   = document.getElementById('admin-card');
const studentCard = document.getElementById('student-card');
const roleInput   = document.getElementById('selected-role');
const formHeading = document.getElementById('form-heading');

adminCard.addEventListener('click', function () {
    roleInput.value = 'admin';
    formHeading.textContent = 'Admin Login';
    adminCard.classList.add('selected');
    studentCard.classList.remove('selected');
    document.getElementById('username-label').textContent = 'Username:';
    document.getElementById('username').placeholder = 'Enter your username';
    document.getElementById('username').type = 'text';
});

studentCard.addEventListener('click', function () {
    roleInput.value = 'student';
    formHeading.textContent = 'Student Login';
    studentCard.classList.add('selected');
    adminCard.classList.remove('selected');
    document.getElementById('username-label').textContent = 'Email:';
    document.getElementById('username').placeholder = 'Enter your email';
    document.getElementById('username').type = 'email';
});

// Form submit
document.getElementById('login-form').addEventListener('submit', async function (e) {
    e.preventDefault();

    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    const role     = document.getElementById('selected-role').value;
    const errorEl  = document.getElementById('error-message');
    const loginBtn = document.getElementById('login-btn');

    errorEl.textContent = '';
    loginBtn.textContent = 'Logging in...';
    loginBtn.disabled = true;

    try {
        const res  = await fetch(`${API}/auth/login`, {
            method:  'POST',
            headers: { 'Content-Type': 'application/json' },
            body:    JSON.stringify({ username, password })
        });

        const data = await res.json();

        if (res.ok) {
            // Sab kuch localStorage mein save karo
            localStorage.setItem('token',    data.access_token);
            localStorage.setItem('userRole', data.role);
            localStorage.setItem('userName', username);
            localStorage.setItem('userRoll', username);

            // Agar student hai toh student ID aur naam bhi fetch karo
            if (data.role === 'student') {
                try {
                    const studRes  = await fetch(`${API}/students/`);
                    const students = await studRes.json();
                    // Email se match karke student dhundo
                    const me = students.find(s => s.email === username);
                    if (me) {
                        localStorage.setItem('userId',   me.id);
                        localStorage.setItem('userName', me.full_name); // naam save karo email nahi
                    }
                } catch(e) { /* silent fail */ }
            }

            // Role check — agar selected role aur actual role match nahi kiya
            if (data.role !== role) {
                errorEl.style.color = 'red';
                errorEl.textContent = `You are not a ${role}. Redirecting to correct portal...`;
            }

            // Redirect
            if (data.role === 'admin') {
                window.location.href = 'admin/dashboard.html';
            } else {
                window.location.href = 'student/dashboard.html';
            }
        } else {
            errorEl.style.color = 'red';
            errorEl.textContent = data.detail || 'Login failed!';
            loginBtn.textContent = 'Login →';
            loginBtn.disabled = false;
        }

    } catch (err) {
        errorEl.style.color = 'red';
        errorEl.textContent = 'Server se connect nahi ho paya. Backend chal raha hai?';
        loginBtn.textContent = 'Login →';
        loginBtn.disabled = false;
    }
});
