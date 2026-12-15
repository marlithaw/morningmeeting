#!/usr/bin/env python3
# Week 18 Tuesday and Wednesday: Winter Creation Days.
# One project over two days (Tuesday plan and build, Wednesday finish), set up during Thursday's Morning Spark before Friday Cypher.
# K-2: pipe cleaner crafts. Grades 3-8: each room picks Option A (ornaments for the hallway trees) or Option B (the door decoration contest).
# Morning Spark (arrival) and Morning Meeting are both build time on Tuesday and Wednesday.

CRAFT_DAYS = (2, 3)

# How-to videos (YouTube). Shorts loop on the projector during arrival.
VID = {
 'pipe':  ('VI9-cXWF3tE', 'Pipe Cleaner Ornaments', 'Adornos de limpiapipas'),
 'p_wreath': ('VI9-cXWF3tE', 'Wreath', 'Corona', 0, 95, 'wreath'),
 'p_present': ('VI9-cXWF3tE', 'Present', 'Regalo', 160, 272, 'gift'),
 'p_tree': ('VI9-cXWF3tE', 'Tree', 'Árbol', 273, 389, 'tree'),
 'p_cane': ('VI9-cXWF3tE', 'Candy Cane', 'Bastón de caramelo', 393, 430, 'cane'),
 'pflake': ('dQMbrsZYF3U', 'Pipe Cleaner Snowflake', 'Copo de nieve de limpiapipas'),
 'ball':  ('56yn0sEXNfI', 'Paper Ornament Ball', 'Bola de adorno de papel'),
 'snowman': ('Nb4U56bkR2U', 'Snowman Ornament', 'Adorno de muñeco de nieve'),
 'flake': ('ZiArrEa8veM', 'Paper Snowflake', 'Copo de nieve de papel'),
}

PHOTO = 'door-example.jpg'
PHOTO_ALT = 'A hallway decorated by two classes: a train station wall with a window, snow along the bottom, a train track door, and a train engine door with a paper handprint wreath. Train tracks are taped on the floor.'

CRAFT_DAYINFO = {
 2: dict(title=('Winter Creation Day: Plan and Build', 'Día de creación de invierno: planea y construye'),
         summary='One project, two days. Rooms pick their project, learn the steps from a short how-to video, and build with safe hands and shared materials. K–2 makes pipe cleaner crafts; grades 3–8 make ornaments for the hallway trees or a piece for the door decoration contest.',
         welcome=('Today and tomorrow, we build something winter for our school. Today we plan and start building.', 'Hoy y mañana construimos algo de invierno para nuestra escuela. Hoy planeamos y empezamos a construir.'),
         hero='snowflake', reg3=('Calm hands, ready to build', 'Manos tranquilas, listas para construir'),
         tag='Indiana SEL 4A Relationship Skills · 2A Self-Management',
         ground='Ground rule for both days: everyone builds, everyone shares the materials, and everyone cleans up.'),
 3: dict(title=('Winter Creation Day: Finish and Show', 'Día de creación de invierno: termina y muestra'),
         summary='Day two of the same project. Rooms finish their creations, add the final details, and get them ready to go up during Thursday’s Morning Spark.',
         welcome=('Yesterday we started. Today we finish our winter creations and get them ready to show the whole school.', 'Ayer empezamos. Hoy terminamos nuestras creaciones de invierno y las preparamos para mostrarlas a toda la escuela.'),
         hero='star', reg3=('Proud of my work', 'Orgulloso de mi trabajo'),
         tag='Indiana SEL 2C Self-Management · 4A Relationship Skills',
         ground='Ground rule for today: finish it, check it, clean it up. Tomorrow it goes up for everyone to see.'),
}

# Shared option builders ------------------------------------------------------
K2_OPTIONS = [
 dict(key='Option 1', key_es='Opción 1', title=('Pipe Cleaner Ornaments', 'Adornos de limpiapipas'), icon='pipe',
      videos=[VID['p_wreath'], VID['p_present'], VID['p_tree'], VID['p_cane']], where=('Pick one. For our hallway tree or our class display.', 'Escoge uno. Para el árbol del pasillo o la exhibición de la clase.'),
      mats=[('pipe', 'Pipe cleaners', 'Limpiapipas')]),
 dict(key='Option 2', key_es='Opción 2', title=('Pipe Cleaner Snowflake', 'Copo de nieve de limpiapipas'), icon='snowflake',
      videos=[VID['pflake']], where=('For our hallway tree or our class display', 'Para el árbol del pasillo o la exhibición de la clase'),
      mats=[('pipe', 'Pipe cleaners', 'Limpiapipas')]),
]

def big_options(level):
    door_line = (('Make it winter. Make it ours. Make it big.', 'Que sea de invierno. Que sea nuestra. Que sea grande.') if level == '35'
                 else ('Big idea, clean details, every hand on it.', 'Gran idea, detalles limpios, todas las manos en ella.'))
    crews = ([('pencil', 'Designers: sketch the plan', 'Diseñadores: dibujan el plan'), ('scissors', 'Cutters: cut the shapes', 'Cortadores: cortan las figuras'),
              ('glue', 'Builders: glue and layer', 'Constructores: pegan y unen capas'), ('star', 'Finishers: add the details', 'Detallistas: agregan los detalles')] if level == '35'
             else [('pencil', 'Design lead: owns the plan', 'Líder de diseño: se encarga del plan'), ('scissors', 'Cut crew: clean, sharp shapes', 'Equipo de corte: figuras limpias'),
                   ('glue', 'Build crew: layers and depth', 'Equipo de armado: capas y profundidad'), ('star', 'Detail crew: snow, lights, lettering', 'Equipo de detalles: nieve, luces, letras')])
    return [
     dict(key='Option A', key_es='Opción A', title=('Hallway Tree Ornaments', 'Adornos para el árbol del pasillo'), icon='tree',
          videos=[VID['ball'], VID['snowman'], VID['flake']],
          where=('Pick one style. Build one great ornament for the hallway tree.', 'Escoge un estilo. Construye un gran adorno para el árbol del pasillo.'),
          mats=[('paint', 'Construction paper', 'Papel de construcción'), ('scissors', 'Scissors', 'Tijeras'), ('glue', 'Glue', 'Pegamento'), ('loop', 'A paper loop to hang it', 'Un aro de papel para colgarlo')]),
     dict(key='Option B', key_es='Opción B', title=('Door Decoration Contest', 'Concurso de decoración de puertas'), icon='door',
          photo=True, challenge=('One of our doors so far. Can our room top this?', 'Una de nuestras puertas hasta ahora. ¿Puede nuestro salón superarla?'),
          where=door_line, crews=crews,
          mats=[('paint', 'Construction paper', 'Papel de construcción'), ('scissors', 'Scissors', 'Tijeras'), ('glue', 'Glue and tape', 'Pegamento y cinta')]),
    ]

CRAFT_L = {}

# ---------------- K-2 ----------------
CRAFT_L[(2, 'k2')] = dict(craft=True,
  target=('I can build my winter creation with safe hands.', 'Puedo construir mi creación de invierno con manos seguras.'),
  oitems=[('hand', 'Safe hands', 'Manos seguras'), ('friends', 'Share', 'Comparto'), ('clean', 'Clean up', 'Limpio')],
  options=K2_OPTIONS, look_h=('Watch how to make it', 'Mira cómo hacerlo'),
  jobs_h=('Our jobs', 'Nuestros trabajos'),
  jobs=[('tray', 'Materials helper', 'Ayudante de materiales'), ('clean', 'Clean-up helper', 'Ayudante de limpieza'), ('friends', 'Everyone builds', 'Todos construyen')],
  jobs_line=('Pipe cleaner ends are pokey. Tuck the ends in and keep them pointing down.', 'Las puntas de los limpiapipas pican. Dobla las puntas y mantenlas hacia abajo.'),
  build_h=('Build Time', 'Hora de construir'),
  steps=[('eye', 'Watch one step.', 'Mira un paso.'), ('pipe', 'Do that step.', 'Haz ese paso.'), ('hand', 'Stuck? Raise your hand and wait.', '¿Atorado? Levanta la mano y espera.')],
  close_h=('Clean Up and Share', 'Limpia y comparte'),
  close=[('tray', 'Pipe cleaners back in the bin', 'Limpiapipas a la caja'), ('desk', 'Your creation in the class bin', 'Tu creación a la caja de la clase'), ('eye', 'Check the floor', 'Revisa el piso')],
  share=('My favorite part is…', 'Mi parte favorita es…'),
  trans_h=('Tomorrow We Finish', 'Mañana terminamos'),
  trans=('Tomorrow we finish our creations. Today, keep your hands safe and your words kind.', 'Mañana terminamos nuestras creaciones. Hoy, mantén tus manos seguras y tus palabras amables.'),
  trans_icon='snowflake',
  ws='My Winter Creation', names=('Keyla', 'Josiah', 'Marisol', 'Darius'),
  live='Safe: “Josiah, you tucked in your pipe cleaner ends. That’s safe hands while we build.”',
  behavior='If a pipe cleaner turns into a toy or a poke, take it calmly and hand back one new piece: “Pipe cleaners stay on the table and point down.” Praise a student who is building, then keep circulating.',
  evidence='The child follows one step at a time, shares the bin, keeps the ends tucked, and helps clean up.',
  diff='Kindergarten: twist two pipe cleaners together with an adult’s help and make one simple shape. Grade 1: follow the video one step at a time. Grade 2: add a second color or a pattern.',
)
CRAFT_L[(3, 'k2')] = dict(CRAFT_L[(2, 'k2')],
  target=('I can finish my creation and get it ready to show.', 'Puedo terminar mi creación y prepararla para mostrarla.'),
  oitems=[('star', 'Finish it', 'Termínala'), ('hand', 'Safe hands', 'Manos seguras'), ('clean', 'Clean up', 'Limpio')],
  look_h=('Watch the step you are on', 'Mira el paso en el que vas'),
  jobs_h=('Finish Strong Check', 'Revisión final'),
  jobs=[('hand', 'Ends tucked in', 'Puntas dobladas'), ('loop', 'A loop to hang it', 'Un aro para colgarla'), ('pencil', 'My name on a tag', 'Mi nombre en una etiqueta')],
  jobs_line=('Finished early? Help a friend by holding a piece. Do not do it for them.', '¿Terminaste antes? Ayuda a un amigo sosteniendo una pieza. No lo hagas por él.'),
  steps=[('pipe', 'Finish your last steps.', 'Termina tus últimos pasos.'), ('loop', 'Make a loop to hang it.', 'Haz un aro para colgarla.'), ('star', 'Hold it up when you are done.', 'Levántala cuando termines.')],
  close_h=('Show and Clean Up', 'Muestra y limpia'),
  share=('I made a… I am proud of…', 'Hice un… Estoy orgulloso de…'),
  trans_h=('Tomorrow It Goes Up', 'Mañana la colgamos'),
  trans=('Tomorrow morning, we hang our creations for the whole school to see.', 'Mañana en la mañana colgamos nuestras creaciones para que toda la escuela las vea.'),
  trans_icon='tree',
  live='Responsible: “Marisol, you made your loop and put your name tag on. That’s finishing strong.”',
  evidence='The child finishes the creation, tucks the ends, adds a hanging loop and name tag, and says one thing they are proud of.',
)

# ---------------- 3-5 ----------------
CRAFT_L[(2, '35')] = dict(craft=True,
  target=('I can plan and build a winter creation with my class, sharing materials and doing my job.', 'Puedo planear y construir una creación de invierno con mi clase, compartiendo materiales y haciendo mi trabajo.'),
  oitems=[('target', 'Pick the plan', 'Escoge el plan'), ('friends', 'Do your job', 'Haz tu trabajo'), ('clean', 'Clean up', 'Limpia')],
  options=big_options('35'), look_h=('Watch how to make it', 'Mira cómo hacerlo'),
  jobs_h=('Everyone Builds, Everyone Has a Job', 'Todos construyen, todos tienen un trabajo'),
  jobs=[('tray', 'Materials manager: hands out and counts back', 'Encargado de materiales: reparte y cuenta al devolver'), ('clean', 'Clean-up captain: leads the reset', 'Capitán de limpieza: dirige el orden'), ('scissors', 'Scissor safety: walk, point down, hand it over handle first', 'Tijeras seguras: camina, punta hacia abajo, entrégalas por el mango')],
  jobs_line=('Ornament rooms: everyone makes one. Door rooms: every crew owns one part.', 'Salones de adornos: cada uno hace uno. Salones de puerta: cada equipo se encarga de una parte.'),
  build_h=('Build Time', 'Hora de construir'),
  steps=[('pencil', 'Plan it: sketch your design.', 'Planéalo: dibuja tu diseño.'), ('scissors', 'Build it: one step at a time.', 'Constrúyelo: un paso a la vez.'), ('eye', 'Check it: does it match your plan?', 'Revísalo: ¿se parece a tu plan?')],
  close_h=('Clean Up and Share', 'Limpia y comparte'),
  close=[('tray', 'Materials counted back', 'Materiales contados y devueltos'), ('desk', 'Projects in the class bin, name on it', 'Proyectos en la caja de la clase, con nombre'), ('eye', 'Floor check', 'Revisión del piso')],
  share=('Today I built… Tomorrow I will…', 'Hoy construí… Mañana voy a…'),
  trans_h=('Tomorrow We Finish', 'Mañana terminamos'),
  trans=('Tomorrow we finish and get it ready to go up. Today, carry the same teamwork into class.', 'Mañana terminamos y la preparamos para colgarla. Hoy, lleva el mismo trabajo en equipo a la clase.'),
  trans_icon='snowflake',
  ws='Design Plan', names=('Lucia', 'Andre', 'Sofia', 'Malik'),
  live='Responsible: “Sofia, you counted every pair of scissors back in. That’s owning your job.”',
  behavior='If materials become a tug-of-war, pause the table for ten seconds: “Hands off. Materials manager, hand out again.” Restart and praise the first person who asks politely. Unsafe scissor use means the scissors rest and the student holds or glues for today.',
  evidence='The student sketches a plan, builds at least the first steps, does their job, and helps reset the room.',
  diff='Grade 3: follow the video one step at a time and use the sketch box on the plan sheet. Grades 4–5: add one detail that makes the piece your own. Students who need it can trace a shape instead of drawing it.',
)
CRAFT_L[(3, '35')] = dict(CRAFT_L[(2, '35')],
  target=('I can finish my part, check the details, and get our creation ready to show.', 'Puedo terminar mi parte, revisar los detalles y preparar nuestra creación para mostrarla.'),
  oitems=[('star', 'Finish your part', 'Termina tu parte'), ('eye', 'Check the details', 'Revisa los detalles'), ('clean', 'Clean up', 'Limpia')],
  look_h=('Rewatch the step you are on', 'Vuelve a ver el paso en el que vas'),
  jobs_h=('Finish Strong Checklist', 'Lista para terminar fuertes'),
  jobs=[('glue', 'Glue is dry and pieces are tight', 'El pegamento está seco y las piezas firmes'), ('loop', 'Ornaments: a loop to hang it', 'Adornos: un aro para colgarlo'), ('door', 'Door: every piece laid out and labeled for tomorrow', 'Puerta: cada pieza acomodada y marcada para mañana')],
  jobs_line=('Finished early? Ask, “How can I help?” Help, but let your classmate do the work.', '¿Terminaste antes? Pregunta: “¿Cómo puedo ayudar?” Ayuda, pero deja que tu compañero haga el trabajo.'),
  steps=[('scissors', 'Finish your last steps.', 'Termina tus últimos pasos.'), ('star', 'Add one detail that makes it ours.', 'Agrega un detalle que la haga nuestra.'), ('eye', 'Check it with the checklist.', 'Revísala con la lista.')],
  close_h=('Show and Clean Up', 'Muestra y limpia'),
  share=('I made… I am proud of… because…', 'Hice… Estoy orgulloso de… porque…'),
  trans_h=('Tomorrow It Goes Up', 'Mañana la colgamos'),
  trans=('Tomorrow during Morning Spark, our creations go up for the whole school to see.', 'Mañana durante Morning Spark, nuestras creaciones se cuelgan para que toda la escuela las vea.'),
  trans_icon='tree',
  live='Respectful: “Andre, you asked how you could help and let Lucia do her part. That’s teamwork.”',
  evidence='The student finishes their part, checks it against the list, says one thing they are proud of and why, and helps reset the room.',
)

# ---------------- 6-8 ----------------
CRAFT_L[(2, '68')] = dict(craft=True,
  target=('I can plan and build a winter piece that represents our class, with clean work and shared materials.', 'Puedo planear y construir una pieza de invierno que represente a nuestra clase, con trabajo limpio y materiales compartidos.'),
  oitems=[('target', 'Commit to a plan', 'Comprométete con un plan'), ('friends', 'Own your role', 'Asume tu papel'), ('clean', 'Leave it clean', 'Déjalo limpio')],
  options=big_options('68'), look_h=('Study the build', 'Estudia cómo se hace'),
  jobs_h=('Every Role Matters', 'Cada papel importa'),
  jobs=[('tray', 'Materials lead: hands out, counts back', 'Líder de materiales: reparte y cuenta al devolver'), ('clean', 'Reset lead: room looks better than we found it', 'Líder de orden: el salón queda mejor que como lo encontramos'), ('scissors', 'Tool safety: walk, point down, handle first', 'Herramientas seguras: camina, punta abajo, por el mango')],
  jobs_line=('Ornament rooms: everyone builds one. Door rooms: every crew owns one part of the door.', 'Salones de adornos: cada uno construye uno. Salones de puerta: cada equipo se encarga de una parte de la puerta.'),
  build_h=('Build Time', 'Hora de construir'),
  steps=[('pencil', 'Sketch it: commit to one design.', 'Dibújalo: comprométete con un diseño.'), ('scissors', 'Build it: clean cuts, clean edges.', 'Constrúyelo: cortes limpios, bordes limpios.'), ('eye', 'Check it: would you put your name on it?', 'Revísalo: ¿le pondrías tu nombre?')],
  close_h=('Reset and Share', 'Ordena y comparte'),
  close=[('tray', 'Materials counted back', 'Materiales contados y devueltos'), ('desk', 'Work stored, name on it', 'Trabajo guardado, con nombre'), ('eye', 'Floor and tables clear', 'Piso y mesas limpias')],
  share=('Our design idea is… My part is…', 'Nuestra idea de diseño es… Mi parte es…'),
  trans_h=('Tomorrow We Finish', 'Mañana terminamos'),
  trans=('Tomorrow we finish and get it ready to go up. Bring the same focus to class today.', 'Mañana terminamos y la preparamos para colgarla. Lleva el mismo enfoque a la clase hoy.'),
  trans_icon='snowflake',
  ws='Design Plan', names=('Camila', 'Jordan', 'Brianna', 'Isaiah'),
  live='Responsible: “Isaiah, your crew finished its cuts and reset the table without being asked. That’s owning your role.”',
  behavior='If the contest turns into trash talk about other rooms, name it once: “We compete by building, not by roasting.” Redirect to the work. Unsafe tool use means the tools rest and the student takes a holding or gluing role for today.',
  evidence='The student commits to a design, builds their part with clean work, and helps reset the room.',
  diff='Grade 6: choose a role and follow the video or crew plan step by step. Grades 7–8: add one design choice that makes the piece clearly your class. Students can sketch, trace, or describe their idea to the design lead.',
)
CRAFT_L[(3, '68')] = dict(CRAFT_L[(2, '68')],
  target=('I can finish my part with quality and get our piece ready to represent our class.', 'Puedo terminar mi parte con calidad y preparar nuestra pieza para representar a nuestra clase.'),
  oitems=[('star', 'Finish with quality', 'Termina con calidad'), ('eye', 'Check the details', 'Revisa los detalles'), ('clean', 'Leave it clean', 'Déjalo limpio')],
  look_h=('Rewatch the step you are on', 'Vuelve a ver el paso en el que vas'),
  jobs_h=('Quality Check', 'Revisión de calidad'),
  jobs=[('glue', 'Secure: glue dry, nothing loose', 'Firme: pegamento seco, nada suelto'), ('loop', 'Ornaments: hanging loop attached', 'Adornos: aro para colgar puesto'), ('door', 'Door: pieces laid out in order for tomorrow', 'Puerta: piezas en orden para mañana')],
  jobs_line=('Done early? Ask a crew what they need. Support the work; do not take it over.', '¿Terminaste antes? Pregúntale a un equipo qué necesita. Apoya el trabajo; no lo tomes.'),
  steps=[('scissors', 'Finish your part.', 'Termina tu parte.'), ('star', 'Add the detail that makes it ours.', 'Agrega el detalle que la hace nuestra.'), ('eye', 'Run the quality check.', 'Haz la revisión de calidad.')],
  close_h=('Reset and Show', 'Ordena y muestra'),
  share=('The detail I am most proud of is… because…', 'El detalle del que estoy más orgulloso es… porque…'),
  trans_h=('Tomorrow It Goes Up', 'Mañana la colgamos'),
  trans=('Tomorrow during Morning Spark, our work goes up for the whole building to see.', 'Mañana durante Morning Spark, nuestro trabajo se cuelga para que todo el edificio lo vea.'),
  trans_icon='tree',
  live='Respectful: “Brianna, you asked the detail crew what they needed and let them lead. That’s supporting the work.”',
  evidence='The student finishes their part to the quality check, names one detail they are proud of and why, and helps reset the room.',
)
