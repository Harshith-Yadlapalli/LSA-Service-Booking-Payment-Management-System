async function login(event) {
    event.preventDefault();

    const username =
        document.getElementById("username").value.trim();

    const password =
        document.getElementById("password").value;

    const message =
        document.getElementById("errorMessage");

    const loginButton =
        document.getElementById("loginButton");

    message.style.display = "none";

    if (!username || !password) {
        message.textContent =
            "Username and password are required.";

        message.style.display = "block";

        return;
    }

    loginButton.disabled = true;
    loginButton.textContent = "Logging in...";

    try {
        const response = await fetch(
            "/api/v1/auth/login/",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    username: username,
                    password: password
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            message.textContent =
                data.detail ||
                "Invalid username or password.";

            message.style.display = "block";

            loginButton.disabled = false;
            loginButton.textContent =
                "Login as User";

            return;
        }

        localStorage.setItem(
            "access_token",
            data.access
        );

        localStorage.setItem(
            "refresh_token",
            data.refresh
        );

        window.location.href =
            "/dashboard/";

    } catch (error) {
        message.textContent =
            "Unable to connect to the server.";

        message.style.display = "block";

        loginButton.disabled = false;
        loginButton.textContent =
            "Login as User";
    }
}


function selectLoginType(type) {

    const userButton =
        document.getElementById("userButton");

    const adminButton =
        document.getElementById("adminButton");

    const loginButton =
        document.getElementById("loginButton");

    const loginMode =
        document.getElementById("loginMode");

    const adminInfo =
        document.getElementById("adminInfo");

    const errorMessage =
        document.getElementById("errorMessage");

    if (errorMessage) {
        errorMessage.style.display = "none";
    }

    if (type === "admin") {

        userButton.classList.remove("active");

        adminButton.classList.add("active");

        loginButton.textContent =
            "Open Admin Login";

        loginMode.textContent =
            "Administrator access";

        adminInfo.style.display =
            "block";

        loginButton.type =
            "button";

        loginButton.onclick =
            function () {
                window.location.href =
                    "/admin/";
            };

    } else {

        userButton.classList.add("active");

        adminButton.classList.remove("active");

        loginButton.textContent =
            "Login as User";

        loginMode.textContent =
            "User access";

        adminInfo.style.display =
            "none";

        loginButton.type =
            "submit";

        loginButton.onclick =
            null;
    }
}