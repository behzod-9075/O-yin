
extends Node3D

const WALK_SPEED = 5.0
const RUN_SPEED = 9.0
const GRAVITY = 20.0

var player
var camera_pivot
var camera
var buildings = []

func _ready():
    create_world()
    create_player()
    create_city()

func create_world():
    var world = WorldEnvironment.new()
    var environment = Environment.new()
    environment.background_mode = Environment.BG_SKY
    environment.sky = Sky.new()
    environment.sky.sky_material = ProceduralSkyMaterial.new()
    world.environment = environment
    add_child(world)

    var sun = DirectionalLight3D.new()
    sun.rotation_degrees = Vector3(-50, -30, 0)
    sun.light_energy = 1.5
    add_child(sun)

    var ground = MeshInstance3D.new()
    var mesh = PlaneMesh.new()
    mesh.size = Vector2(200, 200)
    ground.mesh = mesh
    var material = StandardMaterial3D.new()
    material.albedo_color = Color(0.25, 0.48, 0.27)
    ground.material_override = material
    add_child(ground)

func create_player():
    player = CharacterBody3D.new()
    player.name = "Player"
    add_child(player)

    var capsule = CapsuleMesh.new()
    capsule.radius = 0.45
    capsule.height = 1.8

    var body = MeshInstance3D.new()
    body.mesh = capsule
    body.position.y = 0.9
    var skin = StandardMaterial3D.new()
    skin.albedo_color = Color(0.15, 0.4, 0.9)
    body.material_override = skin
    player.add_child(body)

    var collider = CollisionShape3D.new()
    var shape = CapsuleShape3D.new()
    shape.radius = 0.45
    shape.height = 1.8
    collider.shape = shape
    collider.position.y = 0.9
    player.add_child(collider)

    camera_pivot = Node3D.new()
    camera_pivot.position.y = 1.5
    player.add_child(camera_pivot)

    camera = Camera3D.new()
    camera.position = Vector3(0, 3, 7)
    camera_pivot.add_child(camera)
    camera.look_at_from_position(camera.position, Vector3.ZERO)

func create_city():
    for x in range(-30, 31, 12):
        for z in range(-30, 31, 12):
            if abs(x) < 8 or abs(z) < 8:
                continue
            create_house(Vector3(x, 0, z))

func create_house(pos):
    var house = MeshInstance3D.new()
    var shape = BoxMesh.new()
    shape.size = Vector3(7, 5, 7)
    house.mesh = shape
    house.position = pos + Vector3(0, 2.5, 0)

    var material = StandardMaterial3D.new()
    material.albedo_color = Color(0.85, 0.78, 0.65)
    house.material_override = material
    add_child(house)
    buildings.append(house)

func _physics_process(delta):
    if player == null:
        return

    var direction = Vector3.ZERO

    if Input.is_key_pressed(KEY_W):
        direction.z -= 1
    if Input.is_key_pressed(KEY_S):
        direction.z += 1
    if Input.is_key_pressed(KEY_A):
        direction.x -= 1
    if Input.is_key_pressed(KEY_D):
        direction.x += 1

    direction = direction.normalized()
    var speed = RUN_SPEED if Input.is_key_pressed(KEY_SHIFT) else WALK_SPEED

    player.velocity.x = direction.x * speed
    player.velocity.z = direction.z * speed

    if not player.is_on_floor():
        player.velocity.y -= GRAVITY * delta
    else:
        player.velocity.y = 0

    player.move_and_slide()
    
