# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class ProAdaptadorWifi(models.Model):
    adawif_id = models.AutoField(primary_key=True, db_comment='Id')
    adawif_velocidad = models.IntegerField(db_comment='Velocidad')
    adawif_fktipoconexion = models.ForeignKey('ProTipoConexionAdaptador', models.DO_NOTHING, db_column='adawif_fktipoConexion', db_comment='TipoConexion')  # Field name made lowercase.
    adawif_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='adawif_fkmodelo', db_comment='Modelo')
    adawif_fkestadoadaptadorwifi = models.ForeignKey('ProEstado', models.DO_NOTHING, db_column='adawif_fkestadoAdaptadorWifi', db_comment='EstadoAdaptadorWifi')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_adaptador_wifi'


class ProAlmacenamiento(models.Model):
    alm_id = models.AutoField(primary_key=True, db_comment='Id')
    alm_cspacidadgb = models.IntegerField(db_column='alm_cspacidadGB', db_comment='CspacidadGB')  # Field name made lowercase.
    alm_fktipoalmacenamiento = models.ForeignKey('ProTipoAlmacenamiento', models.DO_NOTHING, db_column='alm_fktipoAlmacenamiento', db_comment='TipoAlmacenamiento')  # Field name made lowercase.
    alm_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='alm_fkmodelo', db_comment='Modelo')
    alm_fkinterfaz = models.ForeignKey('ProInterfaz', models.DO_NOTHING, db_column='alm_fkinterfaz', db_comment='Interfaz')

    class Meta:
        managed = False
        db_table = 'pro_almacenamiento'


class ProAudifono(models.Model):
    aud_id = models.AutoField(primary_key=True, db_comment='Id')
    aud_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='aud_fkmodelo', db_comment='Modelo')
    aud_fktipoaudifono = models.ForeignKey('ProTipoAudifono', models.DO_NOTHING, db_column='aud_fktipoAudifono', db_comment='TipoAudifono')  # Field name made lowercase.
    aud_fkestadoaudifono = models.ForeignKey('ProEstado', models.DO_NOTHING, db_column='aud_fkestadoAudifono', db_comment='EstadoAudifono')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_audifono'


class ProBocina(models.Model):
    boc_id = models.AutoField(primary_key=True, db_comment='Id')
    boc_potencia = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Potencia')
    boc_fkestadobocina = models.ForeignKey('ProEstado', models.DO_NOTHING, db_column='boc_fkestadoBocina', db_comment='EstadoBocina')  # Field name made lowercase.
    boc_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='boc_fkmodelo', db_comment='Modelo')
    boc_fktipoconexion = models.ForeignKey('ProTipoConexionBocina', models.DO_NOTHING, db_column='boc_fktipoConexion', db_comment='TipoConexion')  # Field name made lowercase.
    boc_fktipobocina = models.ForeignKey('ProTipoBocina', models.DO_NOTHING, db_column='boc_fktipoBocina', db_comment='TipoBocina')  # Field name made lowercase.
    boc_fkcantidadbocina = models.ForeignKey('ProCantidadBocina', models.DO_NOTHING, db_column='boc_fkcantidadBocina', db_comment='CantidadBocina')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_bocina'


class ProCantidadBocina(models.Model):
    canboc_id = models.AutoField(primary_key=True, db_comment='Id')
    canboc_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_cantidad_bocina'


class ProCantidadNucleo(models.Model):
    cannuc_id = models.AutoField(primary_key=True, db_comment='Id')
    cannuc_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_cantidad_nucleo'


class ProCantidadVentilador(models.Model):
    canven_id = models.AutoField(primary_key=True, db_comment='Id')
    canven_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_cantidad_ventilador'


class ProCapacidadGB(models.Model):
    capgb_id = models.AutoField(primary_key=True, db_comment='Id')
    capgb_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_capacidad_g_b'


class ProComponente(models.Model):
    com_id = models.AutoField(primary_key=True, db_comment='Id')
    com_nombre = models.CharField(max_length=255, db_comment='Nombre')
    com_fkram = models.ForeignKey('ProRam', models.DO_NOTHING, db_column='com_fkram', db_comment='Ram')
    com_fktarjetagrafica = models.ForeignKey('ProTarjetaGrafica', models.DO_NOTHING, db_column='com_fktarjetaGrafica', db_comment='TarjetaGrafica')  # Field name made lowercase.
    com_fkalmacenamiento = models.ForeignKey(ProAlmacenamiento, models.DO_NOTHING, db_column='com_fkalmacenamiento', db_comment='Almacenamiento')
    com_fkprocesador = models.ForeignKey('ProProcesador', models.DO_NOTHING, db_column='com_fkprocesador', db_comment='Procesador')
    com_fksistemarefrigeracion = models.ForeignKey('ProSistemaRefrigeracion', models.DO_NOTHING, db_column='com_fksistemaRefrigeracion', db_comment='SistemaRefrigeracion')  # Field name made lowercase.
    com_fktarjetamadre = models.ForeignKey('ProTarjetaMadre', models.DO_NOTHING, db_column='com_fktarjetaMadre', db_comment='TarjetaMadre')  # Field name made lowercase.
    com_fkfuentepoder = models.ForeignKey('ProFuentePoder', models.DO_NOTHING, db_column='com_fkfuentePoder', db_comment='FuentePoder')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_componente'


class ProEquipo(models.Model):
    equ_id = models.AutoField(primary_key=True, db_comment='Id')
    equ_nombre = models.CharField(max_length=255, db_comment='Nombre')
    equ_numeroequipo = models.CharField(db_column='equ_numeroEquipo', max_length=255, db_comment='NumeroEquipo')  # Field name made lowercase.
    equ_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='equ_fkmodelo', db_comment='Modelo')
    equ_fkestadoequipo = models.ForeignKey('ProEstado', models.DO_NOTHING, db_column='equ_fkestadoEquipo', db_comment='EstadoEquipo')  # Field name made lowercase.
    equ_fktipoequipo = models.ForeignKey('ProTipoEquipo', models.DO_NOTHING, db_column='equ_fktipoEquipo', db_comment='TipoEquipo')  # Field name made lowercase.
    equ_fktiposistemaoperativo = models.ForeignKey('ProTipoSistemaOperativo', models.DO_NOTHING, db_column='equ_fktipoSistemaOperativo', db_comment='TipoSistemaOperativo')  # Field name made lowercase.
    equ_fechacompra = models.DateField(db_column='equ_fechaCompra', db_comment='FechaCompra')  # Field name made lowercase.
    equ_fkubicacion = models.ForeignKey('ProUbicacion', models.DO_NOTHING, db_column='equ_fkubicacion', db_comment='Ubicacion')
    equ_fkcomponente = models.ForeignKey(ProComponente, models.DO_NOTHING, db_column='equ_fkcomponente', db_comment='Componente')
    equ_fkperiferico = models.ForeignKey('ProPeriferico', models.DO_NOTHING, db_column='equ_fkperiferico', db_comment='Periferico')

    class Meta:
        managed = False
        db_table = 'pro_equipo'


class ProEquipoMantenimiento(models.Model):
    equman_id = models.AutoField(primary_key=True, db_comment='Id')
    equman_fktipomantenimiento = models.ForeignKey('ProTipoMantenimiento', models.DO_NOTHING, db_column='equman_fktipoMantenimiento', db_comment='TipoMantenimiento')  # Field name made lowercase.
    equman_fechainicio = models.DateField(db_column='equman_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    equman_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')
    equman_problemadetectado = models.CharField(db_column='equman_problemaDetectado', max_length=255, db_comment='ProblemaDetectado')  # Field name made lowercase.
    equman_observacion = models.CharField(max_length=255, db_comment='Observacion')
    equman_costo = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Costo')
    equman_piezacambio = models.CharField(db_column='equman_piezaCambio', max_length=255, db_comment='PiezaCambio')  # Field name made lowercase.
    equman_solucion = models.CharField(max_length=255, db_comment='Solucion')
    equman_fechafin = models.DateField(db_column='equman_fechaFin', db_comment='FechaFin')  # Field name made lowercase.
    equman_fkresponsable = models.ForeignKey('ProResponsable', models.DO_NOTHING, db_column='equman_fkresponsable', db_comment='Responsable')
    equman_fkequipo = models.ForeignKey(ProEquipo, models.DO_NOTHING, db_column='equman_fkequipo', db_comment='Equipo')

    class Meta:
        managed = False
        db_table = 'pro_equipo_mantenimiento'


class ProEstado(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_estado'


class ProFuentePoder(models.Model):
    fuepod_id = models.AutoField(primary_key=True, db_comment='Id')
    fuepod_fkmodelo = models.ForeignKey('ProModelo', models.DO_NOTHING, db_column='fuepod_fkmodelo', db_comment='Modelo')
    fuepod_fktipofuentepoder = models.ForeignKey('ProTipoFuentePoder', models.DO_NOTHING, db_column='fuepod_fktipoFuentePoder', db_comment='TipoFuentePoder')  # Field name made lowercase.
    fuepod_potencia = models.IntegerField(db_comment='Potencia')

    class Meta:
        managed = False
        db_table = 'pro_fuente_poder'


class ProIdioma(models.Model):
    idi_id = models.AutoField(primary_key=True, db_comment='Id')
    idi_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_idioma'


class ProInterfaz(models.Model):
    int_id = models.AutoField(primary_key=True, db_comment='Id')
    int_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_interfaz'


class ProMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mar_fkpaisorigen = models.ForeignKey('ProPais', models.DO_NOTHING, db_column='mar_fkpaisOrigen', db_comment='PaisOrigen')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_marca'


class ProModelo(models.Model):
    mod_id = models.AutoField(primary_key=True, db_comment='Id')
    mod_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mod_fkmarca = models.ForeignKey(ProMarca, models.DO_NOTHING, db_column='mod_fkmarca', db_comment='Marca')

    class Meta:
        managed = False
        db_table = 'pro_modelo'


class ProMonitor(models.Model):
    mon_id = models.AutoField(primary_key=True, db_comment='Id')
    mon_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='mon_fkmodelo', db_comment='Modelo')
    mon_pulgada = models.DecimalField(max_digits=15, decimal_places=4, db_comment='Pulgada')
    mon_fktipomonitor = models.ForeignKey('ProTipoMonitor', models.DO_NOTHING, db_column='mon_fktipoMonitor', db_comment='TipoMonitor')  # Field name made lowercase.
    mon_fkestadomonitor = models.ForeignKey(ProEstado, models.DO_NOTHING, db_column='mon_fkestadoMonitor', db_comment='EstadoMonitor')  # Field name made lowercase.
    mon_fkresolucion = models.ForeignKey('ProResolucion', models.DO_NOTHING, db_column='mon_fkresolucion', db_comment='Resolucion')

    class Meta:
        managed = False
        db_table = 'pro_monitor'


class ProMouse(models.Model):
    mou_id = models.AutoField(primary_key=True, db_comment='Id')
    mou_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='mou_fkmodelo', db_comment='Modelo')
    mou_fktipomouse = models.ForeignKey('ProTipoMouse', models.DO_NOTHING, db_column='mou_fktipoMouse', db_comment='TipoMouse')  # Field name made lowercase.
    mou_fkestadomouse = models.ForeignKey(ProEstado, models.DO_NOTHING, db_column='mou_fkestadoMouse', db_comment='EstadoMouse')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_mouse'


class ProPais(models.Model):
    pai_id = models.AutoField(primary_key=True, db_comment='Id')
    pai_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_pais'


class ProPeriferico(models.Model):
    per_id = models.AutoField(primary_key=True, db_comment='Id')
    per_nombre = models.CharField(max_length=255, db_comment='Nombre')
    per_fkmouse = models.ForeignKey(ProMouse, models.DO_NOTHING, db_column='per_fkmouse', db_comment='Mouse')
    per_fkteclado = models.ForeignKey('ProTeclado', models.DO_NOTHING, db_column='per_fkteclado', db_comment='Teclado')
    per_fkbocina = models.ForeignKey(ProBocina, models.DO_NOTHING, db_column='per_fkbocina', db_comment='Bocina')
    per_fkmonitor = models.ForeignKey(ProMonitor, models.DO_NOTHING, db_column='per_fkmonitor', db_comment='Monitor')
    per_fkaudifono = models.ForeignKey(ProAudifono, models.DO_NOTHING, db_column='per_fkaudifono', db_comment='Audifono')
    per_fkadaptadorwifi = models.ForeignKey(ProAdaptadorWifi, models.DO_NOTHING, db_column='per_fkadaptadorWifi', db_comment='AdaptadorWifi')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_periferico'


class ProProcesador(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='pro_fkmodelo', db_comment='Modelo')
    pro_frecuencia = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Frecuencia')
    pro_fkcantidadnucleo = models.ForeignKey(ProCantidadNucleo, models.DO_NOTHING, db_column='pro_fkcantidadNucleo', db_comment='CantidadNucleo')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_procesador'


class ProRam(models.Model):
    ram_id = models.AutoField(primary_key=True, db_comment='Id')
    ram_fktiporam = models.ForeignKey('ProTipoRam', models.DO_NOTHING, db_column='ram_fktipoRam', db_comment='TipoRam')  # Field name made lowercase.
    ram_velocidadmhz = models.IntegerField(db_column='ram_velocidadMHz', db_comment='VelocidadMHz')  # Field name made lowercase.
    ram_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='ram_fkmodelo', db_comment='Modelo')
    ram_fkcapacidadgb = models.ForeignKey(ProCapacidadGB, models.DO_NOTHING, db_column='ram_fkcapacidadGB', db_comment='CapacidadGB')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_ram'


class ProResolucion(models.Model):
    res_id = models.AutoField(primary_key=True, db_comment='Id')
    res_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_resolucion'


class ProResponsable(models.Model):
    res_id = models.AutoField(primary_key=True, db_comment='Id')
    res_nombre = models.CharField(max_length=255, db_comment='Nombre')
    res_apellidopaterno = models.CharField(db_column='res_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    res_apellidomaterno = models.CharField(db_column='res_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    res_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    res_correo = models.CharField(max_length=255, db_comment='Correo')
    res_fkespecialidad = models.ForeignKey('ProTipoEspecialidad', models.DO_NOTHING, db_column='res_fkespecialidad', db_comment='Especialidad')
    res_fkpuesto = models.ForeignKey('ProTipoPuesto', models.DO_NOTHING, db_column='res_fkpuesto', db_comment='Puesto')

    class Meta:
        managed = False
        db_table = 'pro_responsable'


class ProSistemaRefrigeracion(models.Model):
    sisref_id = models.AutoField(primary_key=True, db_comment='Id')
    sisref_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='sisref_fkmodelo', db_comment='Modelo')
    sisref_fktiposistemarefrigeracion = models.ForeignKey('ProTipoSistemaRefrigeracion', models.DO_NOTHING, db_column='sisref_fktipoSistemaRefrigeracion', db_comment='TipoSistemaRefrigeracion')  # Field name made lowercase.
    sisref_cantidadventilador = models.ForeignKey(ProCantidadVentilador, models.DO_NOTHING, db_column='sisref_cantidadVentilador', db_comment='CantidadVentilador')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_sistema_refrigeracion'


class ProTarjetaGrafica(models.Model):
    targra_id = models.AutoField(primary_key=True, db_comment='Id')
    targra_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='targra_fkmodelo', db_comment='Modelo')
    targra_fktipotarjetagrafica = models.ForeignKey('ProTipoTarjetaGrafica', models.DO_NOTHING, db_column='targra_fktipoTarjetaGrafica', db_comment='TipoTarjetaGrafica')  # Field name made lowercase.
    targra_frecuencia = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Frecuencia')

    class Meta:
        managed = False
        db_table = 'pro_tarjeta_grafica'


class ProTarjetaMadre(models.Model):
    tarmad_id = models.AutoField(primary_key=True, db_comment='Id')
    tarmad_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='tarmad_fkmodelo', db_comment='Modelo')
    tarmad_fktiporam = models.ForeignKey('ProTipoRam', models.DO_NOTHING, db_column='tarmad_fktipoRam', db_comment='TipoRam')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pro_tarjeta_madre'


class ProTeclado(models.Model):
    tec_id = models.AutoField(primary_key=True, db_comment='Id')
    tec_fkmodelo = models.ForeignKey(ProModelo, models.DO_NOTHING, db_column='tec_fkmodelo', db_comment='Modelo')
    tec_fktipoteclado = models.ForeignKey('ProTipoTeclado', models.DO_NOTHING, db_column='tec_fktipoTeclado', db_comment='TipoTeclado')  # Field name made lowercase.
    tec_fkestadoteclado = models.ForeignKey(ProEstado, models.DO_NOTHING, db_column='tec_fkestadoTeclado', db_comment='EstadoTeclado')  # Field name made lowercase.
    tec_fkidioma = models.ForeignKey(ProIdioma, models.DO_NOTHING, db_column='tec_fkidioma', db_comment='Idioma')

    class Meta:
        managed = False
        db_table = 'pro_teclado'


class ProTipoAlmacenamiento(models.Model):
    tipalm_id = models.AutoField(primary_key=True, db_comment='Id')
    tipalm_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_almacenamiento'


class ProTipoArea(models.Model):
    tipare_id = models.AutoField(primary_key=True, db_comment='Id')
    tipare_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_area'


class ProTipoAudifono(models.Model):
    tipaud_id = models.AutoField(primary_key=True, db_comment='Id')
    tipaud_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_audifono'


class ProTipoBocina(models.Model):
    tipboc_id = models.AutoField(primary_key=True, db_comment='Id')
    tipboc_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_bocina'


class ProTipoConexionAdaptador(models.Model):
    tipcon_id = models.AutoField(primary_key=True, db_comment='Id')
    tipcon_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_conexion_adaptador'


class ProTipoConexionBocina(models.Model):
    tipcon_id = models.AutoField(primary_key=True, db_comment='Id')
    tipcon_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_conexion_bocina'


class ProTipoEdificio(models.Model):
    tipedi_id = models.AutoField(primary_key=True, db_comment='Id')
    tipedi_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_edificio'


class ProTipoEquipo(models.Model):
    tipequ_id = models.AutoField(primary_key=True, db_comment='Id')
    tipequ_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_equipo'


class ProTipoEspecialidad(models.Model):
    tipesp_id = models.AutoField(primary_key=True, db_comment='Id')
    tipesp_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_especialidad'


class ProTipoFuentePoder(models.Model):
    tipfue_id = models.AutoField(primary_key=True, db_comment='Id')
    tipfue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_fuente_poder'


class ProTipoMantenimiento(models.Model):
    tipman_id = models.AutoField(primary_key=True, db_comment='Id')
    tipman_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_mantenimiento'


class ProTipoMonitor(models.Model):
    tipmon_id = models.AutoField(primary_key=True, db_comment='Id')
    tipmon_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_monitor'


class ProTipoMouse(models.Model):
    tipmou_id = models.AutoField(primary_key=True, db_comment='Id')
    tipmou_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_mouse'


class ProTipoPuesto(models.Model):
    tippue_id = models.AutoField(primary_key=True, db_comment='Id')
    tippue_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_puesto'


class ProTipoRam(models.Model):
    tipram_id = models.AutoField(primary_key=True, db_comment='Id')
    tipram_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_ram'


class ProTipoSistemaOperativo(models.Model):
    tipsis_id = models.AutoField(primary_key=True, db_comment='Id')
    tipsis_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_sistema_operativo'


class ProTipoSistemaRefrigeracion(models.Model):
    tipsis_id = models.AutoField(primary_key=True, db_comment='Id')
    tipsis_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_sistema_refrigeracion'


class ProTipoTarjetaGrafica(models.Model):
    tiptar_id = models.AutoField(primary_key=True, db_comment='Id')
    tiptar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_tarjeta_grafica'


class ProTipoTeclado(models.Model):
    tiptec_id = models.AutoField(primary_key=True, db_comment='Id')
    tiptec_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'pro_tipo_teclado'


class ProUbicacion(models.Model):
    ubi_id = models.AutoField(primary_key=True, db_comment='Id')
    ubi_nombre = models.CharField(max_length=255, db_comment='Nombre')
    ubi_fkarea = models.ForeignKey(ProTipoArea, models.DO_NOTHING, db_column='ubi_fkarea', db_comment='area')
    ubi_fkedificio = models.ForeignKey(ProTipoEdificio, models.DO_NOTHING, db_column='ubi_fkedificio', db_comment='Edificio')

    class Meta:
        managed = False
        db_table = 'pro_ubicacion'
