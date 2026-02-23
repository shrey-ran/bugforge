/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        "./src/**/*.{js,jsx,ts,tsx}",
        "./public/index.html"
    ],
    theme: {
        extend: {
            colors: {
                dark: {
                    900: '#0d1117',
                    800: '#161b22',
                    700: '#21262d',
                    600: '#30363d'
                },
                primary: {
                    500: '#58a6ff',
                    600: '#1f6feb'
                }
            }
        },
    },
    plugins: [],
}
