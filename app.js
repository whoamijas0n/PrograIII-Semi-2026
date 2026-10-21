document.addEventListener("DOMContentLoaded", () => {
    const menu = document.getElementById('mnxImpuestos');
    if (menu) {
        menu.addEventListener('click', e => {
            const enlace = e.target.closest('[data-form]');
            if (!enlace) return;
            e.preventDefault();
            cargarForm(enlace.dataset.form);
        });
    }

    const btnCerrarSesion = document.getElementById('btnCerrarSesion');
    if (btnCerrarSesion) {
        btnCerrarSesion.addEventListener('click', cerrarSesion);
    }
});

function cargarForm(form, callback) {
    if ($(`#${form} > form`).length <= 0) {
        fetch(`/vistas?form=${encodeURIComponent(form)}`)
            .then(response => {
                if (response.redirected) {
                    window.location.href = '/';
                    return '';
                }
                return response.text();
            })
            .then(ventana => {
                if (!ventana) return;
                $(`#${form}`).html(ventana).draggable();
                cerrarVentana();
                if (callback) callback();
            })
            .catch(error => console.error('Error al cargar el formulario:', error));
    } else {
        $(`#${form}`).show();
    }
}

function cerrarVentana() {
    $('.btn-close').off('click').on('click', e => {
        e.preventDefault();
        let form = e.target.dataset.form;
        $(`#${form}`).hide();
    });
}

async function cerrarSesion() {
    if (!confirm('¿Desea cerrar la sesión?')) return;
    try {
        await fetch('/logout', { method: 'POST' });
    } finally {
        window.location.href = '/';
    }
}
