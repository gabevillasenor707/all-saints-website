"""The Spanish side of the All Saints site.

The Spanish pages are not written by hand. build.py assembles each English page exactly as it does for
the English site, then hands the finished page to translate() below, which swaps every piece of English
wording for its Spanish wording from STRINGS. So the two sides always have the same pages, layout and
order, and a Spanish page can never fall out of step with its English one.

When English wording changes, add or change the matching line in STRINGS. Until you do, that sentence
shows in English on the Spanish side and build.py prints it under "Spanish wording missing".

Bible quotations are from the Nueva Biblia de las Américas (NBLA), copied from the NBLA text.
The Westminster Standards are translated here from the English; replace them with the church's
preferred Spanish edition when one is chosen. The church's name stays "All Saints" in Spanish.
"""
import re

# ---------------------------------------------------------------------------------------------------
# Wording: English (exactly as it appears in the English files) -> Spanish
# ---------------------------------------------------------------------------------------------------
STRINGS = {
    # ----- Menu, footer and things on every page -----
    "Skip to content": "Saltar al contenido",
    "Visit": "Visita",
    "About": "Nosotros",
    "About All Saints": "Acerca de All Saints",
    "Beliefs": "Creencias",
    "Leadership": "Liderazgo",
    "History": "Historia",
    "Our worship": "Nuestra adoración",
    "Contact": "Contacto",
    "Plan your visit": "Planifica tu visita",
    "Give": "Ofrendar",
    "Word. Sacraments. Prayer.": "Palabra. Sacramentos. Oración.",
    "&ldquo;To all the saints in Christ Jesus&rdquo; &mdash; Philippians 1:1": "«A todos los santos en Cristo Jesús» — Filipenses 1:1",
    "Gather": "Reunión",
    "The Lord&rsquo;s Day": "El Día del Señor",
    "English service, 10:45 a.m.": "Servicio en inglés, 10:45 a.m.",
    "The Historic Presbyterian Church": "La Iglesia Presbiteriana Histórica",
    "Explore": "Explora",
    "New here": "Nuevo aquí",
    "Come and see": "Ven y ve",
    "Follow": "Síguenos",
    "Our first service is January 24, 2027.": "Nuestro primer servicio es el 24 de enero de 2027.",
    "A daughter church of": "Una iglesia hija de",
    ", working on becoming a mission church of the": ", que trabaja para llegar a ser una iglesia misión de la",
    "Presbyterian Church in America": "Iglesia Presbiteriana en América (PCA)",
    "Photographs of the Historic Presbyterian Church: Frank Schulenburg (CC BY-SA 4.0), Joe Mabel (CC BY-SA 4.0), and Jack Boucher for the Historic American Buildings Survey, 1971 (public domain), via Wikimedia Commons.":
        "Fotografías de la Iglesia Presbiteriana Histórica: Frank Schulenburg (CC BY-SA 4.0), Joe Mabel (CC BY-SA 4.0) y Jack Boucher para el Historic American Buildings Survey, 1971 (dominio público), vía Wikimedia Commons.",
    "Scripture quotations are from the ESV&reg; Bible (The Holy Bible, English Standard Version&reg;), &copy; 2001 by Crossway, a publishing ministry of Good News Publishers. Used by permission. All rights reserved.":
        "Las citas bíblicas son tomadas de la Nueva Biblia de las Américas™ NBLA™ Copyright © 2005 por The Lockman Foundation. Usadas con permiso. Todos los derechos reservados.",
    "All Saints Presbyterian, home": "All Saints Presbyterian, inicio",
    "Primary": "Principal",
    "Footer": "Pie de página",
    "Pause the moving text": "Pausar el texto en movimiento",
    "Get directions": "Cómo llegar",
    "Questions": "Preguntas",
    "Come as you are.": "Ven tal como eres.",
    "Go united in Christ.": "Sal unido en Cristo.",
    "Every Lord&rsquo;s Day in the Historic Presbyterian Church of Jacksonville:": "Cada Día del Señor en la Iglesia Presbiteriana Histórica de Jacksonville:",
    "at 9:00 a.m. and English service at 10:45 a.m.": "a las 9:00 a.m. y servicio en inglés a las 10:45 a.m.",

    # ----- Photographs described for people who cannot see them -----
    "The pink Victorian Gothic Presbyterian church in Jacksonville, Oregon, with its steeple among autumn trees.":
        "La iglesia presbiteriana rosada de estilo gótico victoriano en Jacksonville, Oregón, con su campanario entre árboles de otoño.",
    "The front of the church seen from California Street under a clear blue sky.":
        "El frente de la iglesia visto desde la calle California bajo un cielo azul despejado.",
    "Black and white view down the nave of the Jacksonville Presbyterian church in 1971, with wooden pews, chandeliers and tall painted glass windows.":
        "Vista en blanco y negro de la nave de la iglesia presbiteriana de Jacksonville en 1971, con bancas de madera, candelabros y altos vitrales pintados.",
    "Black and white view down the nave of the Jacksonville Presbyterian church in 1971, with wooden pews and tall painted glass windows.":
        "Vista en blanco y negro de la nave de la iglesia presbiteriana de Jacksonville en 1971, con bancas de madera y altos vitrales pintados.",
    "The white wooden Historic Presbyterian Church of Jacksonville, with its steeple, seen from the street.":
        "La Iglesia Presbiteriana Histórica de Jacksonville, blanca y de madera, con su campanario, vista desde la calle.",

    # ----- Books of the Bible and the Westminster Standards, as they are cited -----
    "John 1:14": "Juan 1:14",
    "Colossians 2:13&ndash;14": "Colosenses 2:13–14",
    "Colossians 1:28": "Colosenses 1:28",
    "2 Timothy 4:2": "2 Timoteo 4:2",
    "Romans 6:3&ndash;5": "Romanos 6:3–5",
    "Colossians 2:12": "Colosenses 2:12",
    "1 Corinthians 10:16&ndash;17": "1 Corintios 10:16–17",
    "1 Thessalonians 5:17": "1 Tesalonicenses 5:17",
    "Acts 1:14": "Hechos 1:14",
    "Matthew 6:10": "Mateo 6:10",
    "Philippians 2:13": "Filipenses 2:13",
    "Philippians 1:12": "Filipenses 1:12",
    "Hebrews 13:17": "Hebreos 13:17",
    "Hebrews 5:14": "Hebreos 5:14",
    "1 Timothy 2:12&ndash;13; 3:1&ndash;13": "1 Timoteo 2:12–13; 3:1–13",
    "Acts 2:38&ndash;39": "Hechos 2:38–39",
    "Acts 2:39": "Hechos 2:39",
    "Acts 2:42": "Hechos 2:42",
    "Colossians 2:11&ndash;12": "Colosenses 2:11–12",
    "John 6:53&ndash;56": "Juan 6:53–56",
    "1 Corinthians 10:16": "1 Corintios 10:16",
    "1 Corinthians 11:28": "1 Corintios 11:28",
    "Mark 10:14": "Marcos 10:14",
    "Deuteronomy 6:6&ndash;7": "Deuteronomio 6:6–7",
    "Joshua 1:8": "Josué 1:8",
    "Westminster Larger Catechism 154": "Catecismo Mayor de Westminster 154",
    "Westminster Shorter Catechism 33": "Catecismo Menor de Westminster 33",
    "Westminster Shorter Catechism 35": "Catecismo Menor de Westminster 35",
    "Westminster Shorter Catechism 60": "Catecismo Menor de Westminster 60",
    "Westminster Shorter Catechism 86": "Catecismo Menor de Westminster 86",
    "Westminster Shorter Catechism 95": "Catecismo Menor de Westminster 95",
    "Westminster Shorter Catechism 96": "Catecismo Menor de Westminster 96",
    "Westminster Shorter Catechism 97": "Catecismo Menor de Westminster 97",
    "Westminster Confession of Faith 1.4": "Confesión de Fe de Westminster 1.4",
    "Westminster Confession of Faith 28.4": "Confesión de Fe de Westminster 28.4",
    "Westminster Confession of Faith, chapter 31": "Confesión de Fe de Westminster, capítulo 31",
    "Westminster Confession of Faith": "Confesión de Fe de Westminster",
    "Westminster Larger Catechism": "Catecismo Mayor de Westminster",
    "Westminster Shorter Catechism": "Catecismo Menor de Westminster",
    "PCA Book of Church Order": "Libro de Orden de la Iglesia de la PCA",

    # ----- Bible quotations: Nueva Biblia de las Américas (NBLA) -----
    "Obey your leaders and submit to them, for they are keeping watch over your souls, as those who will have to give an account.":
        "Obedezcan a sus pastores y sujétense a ellos, porque ellos velan por sus almas, como quienes han de dar cuenta.",
    "But solid food is for the mature, for those who have their powers of discernment trained by constant practice to distinguish good from evil.":
        "Pero el alimento sólido es para los adultos, los cuales por la práctica tienen los sentidos ejercitados para discernir el bien y el mal.",
    "And Peter said to them, &ldquo;Repent and be baptized every one of you in the name of Jesus Christ for the forgiveness of your sins, and you will receive the gift of the Holy Spirit. For the promise is for you and for your children and for all who are far off, everyone whom the Lord our God calls to himself.&rdquo;":
        "Entonces Pedro les dijo: «Arrepiéntanse y sean bautizados cada uno de ustedes en el nombre de Jesucristo para perdón de sus pecados, y recibirán el don del Espíritu Santo. Porque la promesa es para ustedes y para sus hijos y para todos los que están lejos, para tantos como el Señor nuestro Dios llame».",
    "For the promise is for you and for your children and for all who are far off, everyone whom the Lord our God calls to himself.":
        "Porque la promesa es para ustedes y para sus hijos y para todos los que están lejos, para tantos como el Señor nuestro Dios llame.",
    "In him also you were circumcised with a circumcision made without hands, by putting off the body of the flesh, by the circumcision of Christ, having been buried with him in baptism, in which you were also raised with him through faith in the powerful working of God, who raised him from the dead.":
        "También en Él ustedes fueron circuncidados con una circuncisión no hecha por manos, al quitar el cuerpo de la carne mediante la circuncisión de Cristo; habiendo sido sepultados con Él en el bautismo, en el cual también han resucitado con Él por la fe en la acción del poder de Dios, que lo resucitó de entre los muertos.",
    "Truly, truly, I say to you, unless you eat the flesh of the Son of Man and drink his blood, you have no life in you. Whoever feeds on my flesh and drinks my blood has eternal life, and I will raise him up on the last day. For my flesh is true food, and my blood is true drink. Whoever feeds on my flesh and drinks my blood abides in me, and I in him.":
        "En verdad les digo, que si no comen la carne del Hijo del Hombre y beben Su sangre, no tienen vida en ustedes. El que come Mi carne y bebe Mi sangre, tiene vida eterna, y Yo lo resucitaré en el día final. Porque Mi carne es verdadera comida, y Mi sangre es verdadera bebida. El que come Mi carne y bebe Mi sangre, permanece en Mí y Yo en él.",
    "The cup of blessing that we bless, is it not a participation in the blood of Christ? The bread that we break, is it not a participation in the body of Christ?":
        "La copa de bendición que bendecimos, ¿no es la participación en la sangre de Cristo? El pan que partimos, ¿no es la participación en el cuerpo de Cristo?",
    "Let a person examine himself, then, and so eat of the bread and drink of the cup.":
        "Por tanto, examínese cada uno a sí mismo, y entonces coma del pan y beba de la copa.",
    "And they devoted themselves to the apostles&rsquo; teaching and the fellowship, to the breaking of bread and the prayers.":
        "Y se dedicaban continuamente a las enseñanzas de los apóstoles, a la comunión, al partimiento del pan y a la oración.",
    "Let the children come to me; do not hinder them, for to such belongs the kingdom of God.":
        "Dejen que los niños vengan a Mí; no se lo impidan, porque de los que son como estos es el reino de Dios.",
    "And these words that I command you today shall be on your heart. You shall teach them diligently to your children, and shall talk of them when you sit in your house, and when you walk by the way, and when you lie down, and when you rise.":
        "Estas palabras que yo te mando hoy, estarán sobre tu corazón. Las enseñarás diligentemente a tus hijos, y hablarás de ellas cuando te sientes en tu casa y cuando andes por el camino, cuando te acuestes y cuando te levantes.",
    "This Book of the Law shall not depart from your mouth, but you shall meditate on it day and night, so that you may be careful to do according to all that is written in it. For then you will make your way prosperous, and then you will have good success.":
        "Este libro de la ley no se apartará de tu boca, sino que meditarás en él día y noche, para que cuides de hacer todo lo que en él está escrito. Porque entonces harás prosperar tu camino y tendrás éxito.",

    # ----- The Westminster Standards (translated here from the English) -----
    "What are the outward means whereby Christ communicates to us the benefits of his mediation?":
        "¿Cuáles son los medios externos por los cuales Cristo nos comunica los beneficios de su mediación?",
    "The outward and ordinary means whereby Christ communicates to his church the benefits of his mediation, are all his ordinances; especially the word, sacraments, and prayer; all which are made effectual to the elect for their salvation.":
        "Los medios externos y ordinarios por los cuales Cristo comunica a su iglesia los beneficios de su mediación son todas sus ordenanzas, especialmente la Palabra, los sacramentos y la oración, todos los cuales son hechos eficaces a los elegidos para su salvación.",
    "Justification is an act of God&rsquo;s free grace, wherein he pardoneth all our sins, and accepteth us as righteous in his sight, only for the righteousness of Christ imputed to us, and received by faith alone.":
        "La justificación es un acto de la libre gracia de Dios, por el cual Él perdona todos nuestros pecados y nos acepta como justos delante de Él, solo por la justicia de Cristo, que nos es imputada y que recibimos solo por la fe.",
    "Sanctification is the work of God&rsquo;s free grace, whereby we are renewed in the whole man after the image of God, and are enabled more and more to die unto sin, and live unto righteousness.":
        "La santificación es la obra de la libre gracia de Dios, por la cual somos renovados en todo nuestro ser según la imagen de Dios, y somos capacitados para morir cada vez más al pecado y vivir para la justicia.",
    "What is faith in Jesus Christ?": "¿Qué es la fe en Jesucristo?",
    "Faith in Jesus Christ is a saving grace, whereby we receive and rest upon him alone for salvation, as he is offered to us in the gospel.":
        "La fe en Jesucristo es una gracia salvadora, por la cual lo recibimos y descansamos solo en Él para la salvación, tal como se nos ofrece en el evangelio.",
    "To whom is baptism to be administered?": "¿A quiénes se debe administrar el bautismo?",
    "Baptism is not to be administered to any that are out of the visible church, till they profess their faith in Christ, and obedience to him; but the infants of such as are members of the visible church are to be baptized.":
        "El bautismo no debe administrarse a los que están fuera de la iglesia visible, hasta que profesen su fe en Cristo y su obediencia a Él; pero los hijos pequeños de los que son miembros de la iglesia visible han de ser bautizados.",
    "How is the sabbath to be sanctified?": "¿Cómo se ha de santificar el día de reposo?",
    "The sabbath is to be sanctified by a holy resting all that day, even from such worldly employments and recreations as are lawful on other days; and spending the whole time in the public and private exercises of God&rsquo;s worship, except so much as is to be taken up in the works of necessity and mercy.":
        "El día de reposo se ha de santificar con un santo descanso durante todo ese día, aun de aquellas ocupaciones y recreaciones mundanas que son lícitas en otros días; y empleando todo el tiempo en los ejercicios públicos y privados de la adoración a Dios, salvo el que deba dedicarse a las obras de necesidad y de misericordia.",
    "The authority of the Holy Scripture, for which it ought to be believed and obeyed, dependeth not upon the testimony of any man or church, but wholly upon God (who is truth itself), the author thereof; and therefore it is to be received, because it is the Word of God.":
        "La autoridad de la Santa Escritura, por la cual debe ser creída y obedecida, no depende del testimonio de ningún hombre o iglesia, sino enteramente de Dios (quien es la verdad misma), su autor; y por lo tanto debe ser recibida, porque es la Palabra de Dios.",
    "All synods or councils since the apostles&rsquo; times, whether general or particular, may err, and many have erred; therefore they are not to be made the rule of faith or practice, but to be used as a help in both.":
        "Todos los sínodos o concilios desde los tiempos de los apóstoles, ya sean generales o particulares, pueden errar, y muchos han errado; por lo tanto, no deben ser tenidos como regla de fe o de práctica, sino usados como una ayuda en ambas.",
    "Not only those that do actually profess faith in and obedience unto Christ, but also the infants of one or both believing parents are to be baptized.":
        "No solo han de ser bautizados los que de hecho profesan fe en Cristo y obediencia a Él, sino también los hijos pequeños de uno o de ambos padres creyentes.",
    "The Lord&rsquo;s supper is a sacrament, wherein, by giving and receiving bread and wine, according to Christ&rsquo;s appointment, his death is showed forth; and the worthy receivers are, not after a corporal and carnal manner, but by faith, made partakers of his body and blood, with all his benefits, to their spiritual nourishment, and growth in grace.":
        "La Cena del Señor es un sacramento en el cual, al dar y recibir pan y vino según lo establecido por Cristo, se anuncia su muerte; y los que la reciben dignamente son hechos partícipes de su cuerpo y de su sangre, con todos sus beneficios, no de una manera corporal y carnal, sino por la fe, para su alimento espiritual y su crecimiento en la gracia.",
    "It is required of them that would worthily partake of the Lord&rsquo;s supper, that they examine themselves of their knowledge to discern the Lord&rsquo;s body, of their faith to feed upon him, of their repentance, love, and new obedience; lest, coming unworthily, they eat and drink judgment to themselves.":
        "A los que quieran participar dignamente de la Cena del Señor se les requiere que se examinen a sí mismos acerca de su conocimiento para discernir el cuerpo del Señor, de su fe para alimentarse de Él, de su arrepentimiento, amor y nueva obediencia; no sea que, viniendo indignamente, coman y beban juicio para sí mismos.",
    "Who made you? God.": "¿Quién te hizo? Dios.",
    "Children&rsquo;s Catechism, question 1": "Catecismo para Niños, pregunta 1",

    # ----- Home -----
    "All Saints Presbyterian is a Reformed church gathered around the ordinary means of grace: Word, sacraments, and prayer.":
        "All Saints Presbyterian es una iglesia reformada reunida en torno a los medios ordinarios de gracia: Palabra, sacramentos y oración.",
    "Word.": "Palabra.",
    "Sacraments.": "Sacramentos.",
    "Prayer.": "Oración.",
    "Skip": "Saltar",
    "Jacksonville, Oregon": "Jacksonville, Oregón",
    "These are the ordinary ways Christ gives himself to his people.": "Estos son los medios ordinarios por los que Cristo se da a su pueblo.",
    "What we believe": "Lo que creemos",
    "The Lord&rsquo;s Day:": "El Día del Señor:",
    "at 9:00 a.m., English service at 10:45 a.m., 405 E California St, Jacksonville, Oregon. First service January 24, 2027. Working on becoming a mission church of the Presbyterian Church in America.":
        "a las 9:00 a.m., servicio en inglés a las 10:45 a.m., 405 E California St, Jacksonville, Oregón. Primer servicio el 24 de enero de 2027. Trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA).",
    "English service 10:45 a.m.": "Servicio en inglés 10:45 a.m.",
    "First service January 24, 2027": "Primer servicio el 24 de enero de 2027",
    "Word": "Palabra",
    "Sacraments": "Sacramentos",
    "Prayer": "Oración",
    "Working on becoming a mission church of the Presbyterian Church in America": "Trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA)",
    "The ordinary means of grace": "Los medios ordinarios de gracia",
    "Christ&rsquo;s gifts to his church are not hidden. He gives himself through Word, sacraments and prayer.":
        "Los dones de Cristo para su iglesia no están ocultos. Él se da por medio de la Palabra, los sacramentos y la oración.",
    "Decorated letter S": "Letra decorada S",
    "God&rsquo;s eternal Word became man to pay the debt of sin we could not pay. We now preach Jesus Christ diligently from the Scriptures.":
        "La Palabra eterna de Dios se hizo hombre para pagar la deuda del pecado que nosotros no podíamos pagar. Ahora predicamos a Jesucristo con diligencia desde las Escrituras.",
    "In baptism, God signs and seals our union with Christ in his death and resurrection. At his Table, we partake of Christ&rsquo;s body and blood spiritually by faith. The Holy Spirit makes these means of grace effectual for our salvation.":
        "En el bautismo, Dios significa y sella nuestra unión con Cristo en su muerte y resurrección. En su Mesa, participamos del cuerpo y de la sangre de Cristo espiritualmente, por la fe. El Espíritu Santo hace que estos medios de gracia sean eficaces para nuestra salvación.",
    "We pray without ceasing, daily and together in unity, that the will of the": "Oramos sin cesar, cada día y juntos en unidad, para que la voluntad del",
    "Lord": "Señor",
    "our God may be done in us and around us.": "nuestro Dios se haga en nosotros y a nuestro alrededor.",
    "Justified in Christ.": "Justificados en Cristo.",
    "Sanctified by the Spirit.": "Santificados por el Espíritu.",
    "Every Lord&rsquo;s Day at 9:00 and 10:45.": "Cada Día del Señor a las 9:00 y a las 10:45.",
    "Come and worship with us.": "Ven y adora con nosotros.",
    "at 9:00 a.m. English service at 10:45 a.m.": "a las 9:00 a.m. Servicio en inglés a las 10:45 a.m.",
    "Can my children stay in the service?": "¿Pueden mis hijos quedarse en el servicio?",
    "We worship together as a covenant community. Children are welcome to remain throughout the service, with their voices, movement, and needs. Their welcome does not depend on sitting still or remaining quiet.":
        "Adoramos juntos como comunidad del pacto. Los niños son bienvenidos a permanecer durante todo el servicio, con sus voces, su movimiento y sus necesidades. Su bienvenida no depende de que estén quietos ni de que guarden silencio.",
    "May I come to the Lord&rsquo;s Table?": "¿Puedo participar de la Mesa del Señor?",
    "We come to the Lord&rsquo;s Table every Sunday. If you are visiting and wish to receive, please speak with an elder before the service.":
        "Venimos a la Mesa del Señor cada domingo. Si nos visitas y deseas participar, por favor habla con un anciano antes del servicio.",
    "Where do I park, and who do I ask?": "¿Dónde me estaciono y a quién le pregunto?",
    "We meet at 405 E California St, Jacksonville, OR 97530.": "Nos reunimos en 405 E California St, Jacksonville, OR 97530.",
    "Park in the back parking lot, along the side, or by the city hall. Come through the door under the bell for direct access to the sanctuary.":
        "Estaciónate en el estacionamiento de atrás, a un costado, o junto al ayuntamiento. Entra por la puerta bajo la campana para llegar directamente al santuario.",
    "A new church": "Una iglesia nueva",
    "in a historic space": "en un espacio histórico",
    "We gather in the Historic Presbyterian Church of Jacksonville, under glass that came from Italy around Cape Horn.":
        "Nos reunimos en la Iglesia Presbiteriana Histórica de Jacksonville, bajo vitrales que vinieron de Italia rodeando el Cabo de Hornos.",
    "Read the story": "Lee la historia",
    "First worship, November 22": "Primer culto, 22 de noviembre",
    "The sanctuary completed": "El santuario terminado",
    "All Saints begins": "Comienza All Saints",
    "On the Lord&rsquo;s Day &middot; the order of worship": "En el Día del Señor · el orden del culto",
    "God speaks first. By his Word he calls us to come.": "Dios habla primero. Por su Palabra nos llama a venir.",
    "Call to Worship": "Llamado a la adoración",
    "Hymn": "Himno",
    "Corporate Confession": "Confesión corporativa",
    "Comfortable Words": "Palabras de consuelo",
    "Words of comfort are read from Scripture.": "Se leen palabras de consuelo de la Escritura.",
    "Passing of the Peace": "El saludo de la paz",
    "&ldquo;The peace of Christ be with you.&rdquo; &ldquo;And also with you!&rdquo;": "«La paz de Cristo sea con ustedes». «¡Y también contigo!»",
    "At this time, parents who would like to use the nursery (ages 0&ndash;3) may take their children there.":
        "En este momento, los padres que deseen usar la guardería (de 0 a 3 años) pueden llevar allí a sus hijos.",
    "Sermon": "Sermón",
    "Giving": "Ofrenda",
    "We have a box in the back for offerings, and a plate will be passed, but no one is expected to give.":
        "Tenemos una caja atrás para las ofrendas, y se pasará un plato, pero no se espera que nadie dé.",
    "We sing psalms and hymns from the hymnal.": "Cantamos salmos e himnos del himnario.",
    "Doxology": "Doxología",
    "We sing the Doxology.": "Cantamos la Doxología.",
    "We tell the truth about ourselves, aloud and then in silence.": "Decimos la verdad acerca de nosotros mismos, en voz alta y luego en silencio.",
    "Confession of Sin": "Confesión de pecado",
    "We hear from Scripture that in Christ we are forgiven.": "Oímos de la Escritura que en Cristo somos perdonados.",
    "Assurance of Pardon": "Seguridad del perdón",
    "The Bible is read and preached, passage by passage.": "La Biblia se lee y se predica, pasaje por pasaje.",
    "Scripture and Sermon": "Escritura y sermón",
    "We come to the Lord&rsquo;s Table every Sunday.": "Venimos a la Mesa del Señor cada domingo.",
    "The Lord&rsquo;s Supper": "La Cena del Señor",
    "We are sent out under God&rsquo;s blessing.": "Somos enviados bajo la bendición de Dios.",
    "Benediction": "Bendición",

    # ----- Visit -----
    "Visit | All Saints Presbyterian": "Visita | All Saints Presbyterian",
    "Gather with us for worship. A church family gathered around Word, sacraments and prayer.":
        "Reúnete con nosotros para adorar. Una familia de iglesia reunida en torno a la Palabra, los sacramentos y la oración.",
    "Gather with us for worship.": "Reúnete con nosotros para adorar.",
    "Every Lord&rsquo;s Day, which is Sunday, in the Historic Presbyterian Church of Jacksonville.":
        "Cada Día del Señor, que es el domingo, en la Iglesia Presbiteriana Histórica de Jacksonville.",
    "at 9:00 a.m. and the English service at 10:45 a.m.": "a las 9:00 a.m. y el servicio en inglés a las 10:45 a.m.",
    "The Lord&rsquo;s Day, every Sunday": "El Día del Señor, cada domingo",
    "Roughly one hour": "Aproximadamente una hora",
    "Under the bell": "Bajo la campana",
    "Fellowship and a meal": "Comunión y una comida",
    "When": "Cuándo",
    "9:00 and 10:45 a.m.": "9:00 y 10:45 a.m.",
    "Where": "Dónde",
    "The Historic Presbyterian Church, Jacksonville, OR 97530.": "La Iglesia Presbiteriana Histórica, Jacksonville, OR 97530.",
    "Park in the back parking lot, along the side, or by the city hall.": "Estaciónate en el estacionamiento de atrás, a un costado, o junto al ayuntamiento.",
    "Getting in": "Cómo entrar",
    "Come through the door under the bell for direct access to the sanctuary, or enter by the side and back door for the fellowship hall. Restrooms are downstairs in the fellowship hall.":
        "Entra por la puerta bajo la campana para llegar directamente al santuario, o por la puerta lateral y trasera para llegar al salón de compañerismo. Los baños están abajo, en el salón de compañerismo.",
    "What happens in the service": "Qué sucede en el servicio",
    "We read Scripture, pray, sing psalms and hymns, confess our sins, hear the Word preached, and come to the Lord&rsquo;s Table.":
        "Leemos la Escritura, oramos, cantamos salmos e himnos, confesamos nuestros pecados, oímos la Palabra predicada y venimos a la Mesa del Señor.",
    "The order of worship": "El orden del culto",
    "Good to know before you come": "Bueno saberlo antes de venir",
    "We love covenant families together in the service. We offer nursery care for children ages 0&ndash;3 during the worship service.":
        "Nos encanta que las familias del pacto estén juntas en el servicio. Ofrecemos cuidado de guardería para niños de 0 a 3 años durante el servicio de adoración.",
    "Children in worship": "Los niños en la adoración",
    "The Lord&rsquo;s Table": "La Mesa del Señor",
    "Which Bible and which songs do you use?": "¿Qué Biblia y qué cantos usan?",
    "We read from the English Standard Version. We pray the Lord&rsquo;s Prayer in its traditional wording, and we sing psalms and hymns.":
        "Leemos de la Nueva Biblia de las Américas (NBLA). Oramos el Padre Nuestro en su forma tradicional, y cantamos salmos e himnos.",
    "Where do I park?": "¿Dónde me estaciono?",
    "Park in the back parking lot, along the side, or by the city hall. Come through the door under the bell for direct access to the sanctuary, or enter by the side and back door for the fellowship hall.":
        "Estaciónate en el estacionamiento de atrás, a un costado, o junto al ayuntamiento. Entra por la puerta bajo la campana para llegar directamente al santuario, o por la puerta lateral y trasera para llegar al salón de compañerismo.",
    "How long is the service?": "¿Cuánto dura el servicio?",
    "Roughly one hour.": "Aproximadamente una hora.",
    "Where are the restrooms?": "¿Dónde están los baños?",
    "Downstairs in the fellowship hall.": "Abajo, en el salón de compañerismo.",
    "New to a Presbyterian church?": "¿Nuevo en una iglesia presbiteriana?",
    "What to bring": "Qué traer",
    "After the service": "Después del servicio",
    "Afterwards, join us for fellowship and a meal. We are building our church directly after Acts 2:42, devoting ourselves to the believers&rsquo; life.":
        "Después, acompáñanos para tener comunión y una comida. Estamos edificando nuestra iglesia directamente según Hechos 2:42, dedicándonos a la vida de los creyentes.",

    # ----- New to a Presbyterian church? -----
    "New to a Presbyterian church? | All Saints Presbyterian": "¿Nuevo en una iglesia presbiteriana? | All Saints Presbyterian",
    "Anyone may come to worship. What Presbyterian and Reformed mean, why we have a confession, why we baptize children, and who may join.":
        "Cualquiera puede venir a adorar. Qué significan presbiteriano y reformado, por qué tenemos una confesión, por qué bautizamos a los niños y quién puede hacerse miembro.",
    "Anyone may come to worship.": "Cualquiera puede venir a adorar.",
    "We love all expressions of the body.": "Amamos todas las expresiones del cuerpo.",
    "Anyone may come to worship": "Cualquiera puede venir a adorar",
    "Presbyterian": "Presbiteriano",
    "Reformed": "Reformado",
    "Elders": "Ancianos",
    "Scripture": "Escritura",
    "The Westminster Confession": "La Confesión de Westminster",
    "Baptism": "Bautismo",
    "Questions a newcomer asks": "Preguntas de quien llega por primera vez",
    "The name": "El nombre",
    "What does &ldquo;Presbyterian&rdquo; mean?": "¿Qué significa «presbiteriano»?",
    "A church governed by elders together, not by one man.": "Una iglesia gobernada por ancianos en conjunto, no por un solo hombre.",
    "The word comes from the Greek word for elder.": "La palabra viene del término griego para anciano.",
    "To be Presbyterian is to love the historic church and to see the need for reforming the catholic church, which means the universal church. It is not simply reformed in the modern sense, but truly rooted in historic Christianity.":
        "Ser presbiteriano es amar a la iglesia histórica y ver la necesidad de reformar la iglesia católica, que significa la iglesia universal. No es simplemente reformada en el sentido moderno, sino verdaderamente arraigada en el cristianismo histórico.",
    "Who leads the church?": "¿Quién dirige la iglesia?",
    "Christ gave his church elders to keep watch over souls.": "Cristo dio a su iglesia ancianos para velar por las almas.",
    "Their authority is real, but it is under Scripture.": "Su autoridad es real, pero está bajo la Escritura.",
    "We believe the call for elders and deacons is a creational decree, held by men only.":
        "Creemos que el llamado a ser ancianos y diáconos es un decreto de la creación, reservado solo a los hombres.",
    "The tradition": "La tradición",
    "What does &ldquo;Reformed&rdquo; mean?": "¿Qué significa «reformado»?",
    "Reformed churches confess the faith of the early creeds and of the Reformation confessions.":
        "Las iglesias reformadas confiesan la fe de los credos antiguos y de las confesiones de la Reforma.",
    "These include the Westminster Standards and the Heidelberg Catechism. Reformed churches stand in the tradition of teachers like John Calvin. All Saints holds the Westminster Standards.":
        "Entre ellas están los Estándares de Westminster y el Catecismo de Heidelberg. Las iglesias reformadas siguen la tradición de maestros como Juan Calvino. All Saints sostiene los Estándares de Westminster.",
    "It does not close the door to others, but that is what Reformed is.": "No cierra la puerta a otros, pero eso es lo que significa ser reformado.",
    "Why have a confession if Scripture is the final authority?": "¿Por qué tener una confesión si la Escritura es la autoridad final?",
    "The Confession sits under Scripture and never beside it.": "La Confesión está bajo la Escritura y nunca a su lado.",
    "The Westminster Confession is our public summary of what we believe Scripture teaches. Its value to a visitor is honesty: you can read exactly what will be taught here before you come.":
        "La Confesión de Westminster es nuestro resumen público de lo que creemos que enseña la Escritura. Su valor para quien nos visita es la honestidad: puedes leer exactamente lo que se enseñará aquí antes de venir.",
    "Other churches": "Otras iglesias",
    "How do you see other churches?": "¿Cómo ven a otras iglesias?",
    "We want to be a church that feeds on solid food.": "Queremos ser una iglesia que se alimenta de alimento sólido.",
    "The service": "El servicio",
    "What happens in the service?": "¿Qué sucede en el servicio?",
    "The service runs roughly one hour, and it is printed in full, so you can follow every part of it.":
        "El servicio dura aproximadamente una hora y está impreso por completo, para que puedas seguir cada parte.",
    "Why do you baptize children?": "¿Por qué bautizan a los niños?",
    "We plainly hold to the Scriptures and the historic faith.": "Nos aferramos sencillamente a las Escrituras y a la fe histórica.",
    "The church has baptized the children of believers from its earliest centuries.": "La iglesia ha bautizado a los hijos de los creyentes desde sus primeros siglos.",
    "Baptism is the new covenant sign in place of circumcision.": "El bautismo es la señal del nuevo pacto en lugar de la circuncisión.",
    "Belonging": "Pertenecer",
    "Do I have to be Presbyterian to come, or to join?": "¿Tengo que ser presbiteriano para venir o para hacerme miembro?",
    "To become a member, a person needs a credible profession of faith in Christ, not agreement with every line of the Confession. It is the officers who must hold to the Confession in full.":
        "Para hacerse miembro, una persona necesita una profesión de fe creíble en Cristo, no estar de acuerdo con cada línea de la Confesión. Son los oficiales quienes deben sostener la Confesión en su totalidad.",
    "The wider church": "La iglesia más amplia",
    "What denomination is All Saints?": "¿De qué denominación es All Saints?",
    "All Saints is a daughter church of Jacksonville Presbyterian Church.": "All Saints es una iglesia hija de Jacksonville Presbyterian Church.",
    "It is working on becoming a mission church of the Presbyterian Church in America.": "Está trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA).",

    # ----- The Lord's Table -----
    "The Lord&rsquo;s Table | All Saints Presbyterian": "La Mesa del Señor | All Saints Presbyterian",
    "We come to the Lord&rsquo;s Table every Sunday. Who may come, how to prepare, and how the Supper is served.":
        "Venimos a la Mesa del Señor cada domingo. Quién puede venir, cómo prepararse y cómo se sirve la Cena.",
    "The Supper": "La Cena",
    "The Lord&rsquo;s Table.": "La Mesa del Señor.",
    "At his Table, we partake of Christ&rsquo;s body and blood spiritually by faith.": "En su Mesa, participamos del cuerpo y de la sangre de Cristo espiritualmente, por la fe.",
    "Every Sunday": "Cada domingo",
    "One congregation": "Una sola congregación",
    "Questions about the Lord&rsquo;s Supper": "Preguntas sobre la Cena del Señor",
    "What happens at the Table?": "¿Qué sucede en la Mesa?",
    "The invitation": "La invitación",
    "Who may come to the Table?": "¿Quién puede venir a la Mesa?",
    "Baptized Christians who trust in Christ alone for salvation and are members in good standing of a church that preaches the gospel.":
        "Los cristianos bautizados que confían solo en Cristo para su salvación y son miembros en plena comunión de una iglesia que predica el evangelio.",
    "We believe the Lord&rsquo;s Table is for Christians who confess Christ and have been baptized in the name of the Father, and of the Son, and of the Holy Spirit.":
        "Creemos que la Mesa del Señor es para los cristianos que confiesan a Cristo y han sido bautizados en el nombre del Padre, del Hijo y del Espíritu Santo.",
    "If you do not yet confess Christ, or have not been baptized, we invite you during the Lord&rsquo;s Table to pray to God, and to ask him to reveal himself to you by his ordinary means.":
        "Si todavía no confiesas a Cristo, o no has sido bautizado, te invitamos, durante la Mesa del Señor, a orar a Dios y a pedirle que se revele a ti por sus medios ordinarios.",
    "We invite you during the Lord&rsquo;s Table to pray to God, and to ask him to reveal himself to you by his ordinary means.":
        "Te invitamos, durante la Mesa del Señor, a orar a Dios y a pedirle que se revele a ti por sus medios ordinarios.",
    "You need not be Presbyterian.": "No necesitas ser presbiteriano.",
    "Visitors": "Visitantes",
    "Why speak with an elder first?": "¿Por qué hablar primero con un anciano?",
    "If you are visiting and wish to receive, please speak with an elder before the service.": "Si nos visitas y deseas participar, por favor habla con un anciano antes del servicio.",
    "It is a short, friendly greeting, not an examination. The elder asks whether you are baptized, trust in Christ, and belong to a church.":
        "Es un saludo breve y amable, no un examen. El anciano pregunta si estás bautizado, si confías en Cristo y si perteneces a una iglesia.",
    "The invitation is given aloud before the Supper, and a visitor who fits it may come. Speaking with an elder is asked for, not required.":
        "La invitación se da en voz alta antes de la Cena, y el visitante que cumpla con ella puede venir. Hablar con un anciano se pide, no se exige.",
    "Not yet": "Todavía no",
    "What if I am not a believer, or not baptized?": "¿Y si no soy creyente o no estoy bautizado?",
    "We ask you to let the bread and cup pass.": "Te pedimos que dejes pasar el pan y la copa.",
    "You are welcome to remain and watch, and we would love to talk with you afterwards.": "Eres bienvenido a quedarte y observar, y nos encantaría conversar contigo después.",
    "Preparing": "Preparación",
    "How do I prepare to come?": "¿Cómo me preparo para venir?",
    "Before we come to the Table, we take a moment for confession.": "Antes de venir a la Mesa, tomamos un momento para la confesión.",
    "Receiving": "Recibir",
    "How is the Supper served?": "¿Cómo se sirve la Cena?",
    "We take it as one congregation.": "La tomamos como una sola congregación.",
    "You come forward and receive the elements from the elders.": "Pasas al frente y recibes los elementos de manos de los ancianos.",
    "Why every Sunday?": "¿Por qué cada domingo?",
    "We must feed the body of Christ, his church. If we do not, how can we be good shepherds?":
        "Debemos alimentar al cuerpo de Cristo, su iglesia. Si no lo hacemos, ¿cómo podemos ser buenos pastores?",
    "Children": "Niños",
    "May my child come to the Table?": "¿Puede mi hijo venir a la Mesa?",
    "A baptized child comes to the Table after professing faith before the elders.": "Un niño bautizado viene a la Mesa después de profesar su fe ante los ancianos.",

    # ----- What to bring -----
    "What to bring | All Saints Presbyterian": "Qué traer | All Saints Presbyterian",
    "You will get a full bulletin with the service order. We have Bibles, and a meal follows the service.":
        "Recibirás un boletín completo con el orden del servicio. Tenemos Biblias, y después del servicio hay una comida.",
    "What to bring.": "Qué traer.",
    "Do not worry if you have never been to the church.": "No te preocupes si nunca has venido a la iglesia.",
    "A full bulletin with the service order": "Un boletín completo con el orden del servicio",
    "We have Bibles": "Tenemos Biblias",
    "English Standard Version": "Nueva Biblia de las Américas",
    "No one is expected to give": "No se espera que nadie dé",
    "A meal after the service": "Una comida después del servicio",
    "Come as you are": "Ven tal como eres",
    "Questions before a first visit": "Preguntas antes de la primera visita",
    "The bulletin": "El boletín",
    "How will I follow the service?": "¿Cómo voy a seguir el servicio?",
    "You will get a full bulletin with the service order.": "Recibirás un boletín completo con el orden del servicio.",
    "A Bible": "Una Biblia",
    "Do I need to bring a Bible?": "¿Necesito traer una Biblia?",
    "We would love for you to have your own Bible.": "Nos encantaría que tuvieras tu propia Biblia.",
    "If you do not, we have them, and please feel free to take one home. We read from the English Standard Version.":
        "Si no tienes una, aquí tenemos, y con toda confianza puedes llevarte una a casa. Leemos de la Nueva Biblia de las Américas (NBLA).",
    "The offering": "La ofrenda",
    "Am I expected to give?": "¿Se espera que yo dé?",
    "We do not ask for offerings from anyone.": "No le pedimos ofrendas a nadie.",
    "If people feel compelled to support our church, we know it is a blessing from God, member or not.":
        "Si alguien se siente movido a apoyar a nuestra iglesia, sabemos que es una bendición de Dios, sea miembro o no.",
    "We have a box in the back for offerings, and a plate will be passed, but no one is expected to give. Deacons handle all finances.":
        "Tenemos una caja atrás para las ofrendas, y se pasará un plato, pero no se espera que nadie dé. Los diáconos se encargan de todas las finanzas.",
    "The meal": "La comida",
    "Should I bring food for the meal?": "¿Debo traer comida para compartir?",
    "We will provide as much food as possible.": "Proveeremos toda la comida que nos sea posible.",
    "If you feel compelled to share your food, we would love to have it!": "Si te sientes movido a compartir tu comida, ¡nos encantaría recibirla!",
    "Arriving": "La llegada",
    "When should I arrive?": "¿Cuándo debo llegar?",
    "We would love to have you early, but if you come late we will still love to have you!":
        "Nos encantaría que llegaras temprano, pero si llegas tarde, ¡igual nos encantará tenerte con nosotros!",
    "If you are visiting and wish to come to the Lord&rsquo;s Table, please speak with an elder before the service.":
        "Si nos visitas y deseas venir a la Mesa del Señor, por favor habla con un anciano antes del servicio.",

    # ----- Our worship -----
    "Our worship | All Saints Presbyterian": "Nuestra adoración | All Saints Presbyterian",
    "The Lord&rsquo;s Day, part by part.": "El Día del Señor, parte por parte.",
    "The service is printed in full, so you can follow every part of it.": "El servicio está impreso por completo, para que puedas seguir cada parte.",
    "Prayer of Invocation": "Oración de invocación",
    "Hymn or Psalm": "Himno o salmo",
    "Confession of Faith": "Confesión de fe",
    "Pastoral Prayer": "Oración pastoral",
    "Hymn and Benediction": "Himno y bendición",
    "Prepare your heart to glorify God and enjoy him.": "Prepara tu corazón para glorificar a Dios y gozar de Él.",
    "Receive this prayer that the Holy Spirit in you may do the work.": "Recibe esta oración para que el Espíritu Santo en ti haga la obra.",
    "We sing psalms and hymns. We are a church that values musicality, and we do our best to honor that.":
        "Cantamos salmos e himnos. Somos una iglesia que valora la musicalidad, y hacemos lo mejor que podemos para honrarla.",
    "The confession changes with the readings, and is followed by silent confession.": "La confesión cambia con las lecturas, y le sigue una confesión en silencio.",
    "An assurance of pardon is read from Scripture.": "Se lee de la Escritura una seguridad del perdón.",
    "We use the Apostles&rsquo; Creed, the Nicene Creed and the Westminster Catechisms in turn.":
        "Usamos por turno el Credo de los Apóstoles, el Credo Niceno y los Catecismos de Westminster.",
    "We pray the Lord&rsquo;s Prayer in its traditional wording, with &ldquo;debts&rdquo; and &ldquo;debtors&rdquo; and the doxology.":
        "Oramos el Padre Nuestro en su forma tradicional, con «deudas» y «deudores» y la doxología.",
    "Scripture is read from the English Standard Version. Preaching moves consecutively through books of the Bible, beginning with Philippians.":
        "La Escritura se lee de la Nueva Biblia de las Américas (NBLA). La predicación avanza de forma consecutiva por los libros de la Biblia, comenzando con Filipenses.",
    "The benediction is Philippians 1:1&ndash;2.": "La bendición es Filipenses 1:1–2.",
    "The whole covenant community": "Toda la comunidad del pacto",

    # ----- About -----
    "About | All Saints Presbyterian": "Nosotros | All Saints Presbyterian",
    "Our name comes from Philippians 1:1. We belong to Jesus Christ, gathered by his grace to hear his Word, receive his sacraments, and call upon him in prayer.":
        "Nuestro nombre viene de Filipenses 1:1. Pertenecemos a Jesucristo, reunidos por su gracia para oír su Palabra, recibir sus sacramentos e invocarlo en oración.",
    "Bondservants of Christ.": "Siervos de Cristo.",
    "Why we exist": "Por qué existimos",
    "Who we are": "Quiénes somos",
    "Who we are here for": "Para quiénes estamos aquí",
    "The Rogue Valley": "El Valle del Rogue",
    "A daughter church of Jacksonville Presbyterian Church": "Una iglesia hija de Jacksonville Presbyterian Church",
    "We exist because we believe that, as Philippians 1:12 says, we must advance the gospel and fully become bondservants to Christ. We express this through the ordinary means of grace and the fellowship of all the saints.":
        "Existimos porque creemos que, como dice Filipenses 1:12, debemos hacer avanzar el evangelio y llegar a ser plenamente siervos de Cristo. Lo expresamos por los medios ordinarios de gracia y la comunión de todos los santos.",
    "It is ultimately for the glory and enjoyment of God that we should praise his holy name.":
        "En última instancia, es para la gloria de Dios y para gozar de Él que debemos alabar su santo nombre.",
    "All Saints is a daughter church of Jacksonville Presbyterian Church, and we are working on becoming a mission church of the Presbyterian Church in America.":
        "All Saints es una iglesia hija de Jacksonville Presbyterian Church, y estamos trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA).",
    "Scripture is our final authority.": "La Escritura es nuestra autoridad final.",
    "Led by its church planter and governed by a Session of elders.": "Dirigida por su plantador de iglesias y gobernada por un Consistorio de ancianos.",
    "A new church in a historic space.": "Una iglesia nueva en un espacio histórico.",
    "We are here for the whole population of the Rogue Valley, including the Hispanic community as well.":
        "Estamos aquí para toda la población del Valle del Rogue, incluida también la comunidad hispana.",
    "We have nothing new to offer. We gather to hear the same Word, receive the same sacraments, and pray to the same Lord as the saints who gathered here before us.":
        "No tenemos nada nuevo que ofrecer. Nos reunimos para oír la misma Palabra, recibir los mismos sacramentos y orar al mismo Señor que los santos que se reunieron aquí antes que nosotros.",

    # ----- Beliefs -----
    "Beliefs | All Saints Presbyterian": "Creencias | All Saints Presbyterian",
    "Scripture is our final authority. We confess the Christian faith as expressed in the Westminster Confession of Faith and the Larger and Shorter Catechisms.":
        "La Escritura es nuestra autoridad final. Confesamos la fe cristiana tal como se expresa en la Confesión de Fe de Westminster y en los Catecismos Mayor y Menor.",
    "Christ&rsquo;s gifts to his church.": "Los dones de Cristo para su iglesia.",
    "Scripture is our final authority": "La Escritura es nuestra autoridad final",
    "Larger Catechism": "Catecismo Mayor",
    "Shorter Catechism": "Catecismo Menor",
    "The early creeds": "Los credos antiguos",
    "Justified in Christ": "Justificados en Cristo",
    "Sanctified by the Spirit": "Santificados por el Espíritu",
    "Word, sacraments and prayer": "Palabra, sacramentos y oración",
    "Our confession": "Nuestra confesión",
    "We fully affirm the original Westminster Confession and Catechisms, and we submit ourselves to the early creeds.":
        "Afirmamos plenamente la Confesión y los Catecismos de Westminster originales, y nos sometemos a los credos antiguos.",
    "We are working on becoming a mission church of the Presbyterian Church in America, in the Pacific Northwest Presbytery, and we fully subscribe to the PCA Book of Church Order.":
        "Estamos trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA), en el Presbiterio del Noroeste del Pacífico, y suscribimos plenamente el Libro de Orden de la Iglesia de la PCA.",
    "We hold the Pastoral Epistles&rsquo; view of the officers of the church, including only male elders and deacons.":
        "Sostenemos la enseñanza de las Epístolas Pastorales sobre los oficiales de la iglesia, lo que incluye que los ancianos y diáconos sean solo hombres.",
    "From the Shorter Catechism": "Del Catecismo Menor",
    "The gospel": "El evangelio",

    # ----- Leadership -----
    "Leadership | All Saints Presbyterian": "Liderazgo | All Saints Presbyterian",
    "Church Planter and Session.": "Plantador de iglesias y Consistorio.",
    "All Saints is led by its church planter and governed by a Session of elders. The Book of Church Order of the Presbyterian Church in America guides our worship, government, and discipline.":
        "All Saints es dirigida por su plantador de iglesias y gobernada por un Consistorio de ancianos. El Libro de Orden de la Iglesia de la Iglesia Presbiteriana en América (PCA) guía nuestra adoración, gobierno y disciplina.",
    "Church Planter": "Plantador de iglesias",
    "Session": "Consistorio",
    "Sending Session members": "Miembros del Consistorio enviador",
    "Staff": "Personal",
    "Staff &middot; Youth Ministry Director": "Personal · Director del ministerio de jóvenes",
    "Abel has been going to the youth group at JPC for seven years, and has found himself leading Bible studies, preaching at youth groups, and leading school clubs for the majority of those seven. Abel has taken classes at Pacific Bible College, and is currently pursuing a biblical education at Grand Canyon University, and has hopes of attending RTS for seminary in the future. Besides Bible studies with his small group and late night theology conversations, he also enjoys Disneyland vacations and surf trips with his friends.":
        "Abel ha asistido al grupo de jóvenes de JPC durante siete años, y durante la mayor parte de ellos ha dirigido estudios bíblicos, predicado en grupos de jóvenes y dirigido clubes escolares. Abel ha tomado clases en Pacific Bible College, actualmente cursa estudios bíblicos en Grand Canyon University y espera asistir en el futuro al seminario en RTS. Además de los estudios bíblicos con su grupo pequeño y las conversaciones de teología a altas horas de la noche, también disfruta de las vacaciones en Disneyland y de los viajes de surf con sus amigos.",
    "Staff &middot; Children&rsquo;s Ministry Director": "Personal · Directora del ministerio de niños",
    "I have grown up in the Rogue Valley where I was first introduced to Jacksonville Presbyterian through its youth ministry. My involvement in the church grew over the years, leading me to serve as a Nursery Care Worker, where my passion for children&rsquo;s ministry flourished. I am so blessed to now serve as a Children&rsquo;s Ministry Director at All Saints Presbyterian, where I can help kids learn and grow in their faith, and deepen their understanding of the Lord.":
        "Crecí en el Valle del Rogue, donde conocí Jacksonville Presbyterian por medio de su ministerio de jóvenes. Mi participación en la iglesia creció con los años y me llevó a servir como cuidadora en la guardería, donde floreció mi pasión por el ministerio de niños. Es una gran bendición servir ahora como directora del ministerio de niños en All Saints Presbyterian, donde puedo ayudar a los niños a aprender y crecer en su fe, y a profundizar su comprensión del Señor.",
    "Book of Church Order": "Libro de Orden de la Iglesia",
    "The church planter and the elders": "El plantador de iglesias y los ancianos",
    "Gabriel and his wife, Dchenin, grew up in California and moved to Oregon, where they found themselves attending Jacksonville Presbyterian Church, only to be called by God to share His love for His people and plant a bilingual church in the Rogue Valley. Gabriel is currently working on his MDiv from Reformed Theological Seminary and enjoys running ultramarathons and bow hunting for fun.":
        "Gabriel y su esposa, Dchenin, crecieron en California y se mudaron a Oregón, donde comenzaron a asistir a Jacksonville Presbyterian Church, y allí Dios los llamó a compartir Su amor por Su pueblo y a plantar una iglesia bilingüe en el Valle del Rogue. Gabriel actualmente estudia su maestría en Divinidad (MDiv) en Reformed Theological Seminary, y por gusto corre ultramaratones y caza con arco.",
    "Names to be added soon.": "Los nombres se añadirán pronto.",
    "Coming soon": "Próximamente",
    "Speak with an elder": "Habla con un anciano",
    "Elder training": "Formación de ancianos",
    "What do our elders go through?": "¿Por qué proceso pasan nuestros ancianos?",
    "The goal of all our elders is to become ad fontes readers and to glorify God.":
        "La meta de todos nuestros ancianos es llegar a ser lectores ad fontes y glorificar a Dios.",
    "We take the calling and roles of our leadership and of anyone on staff seriously, and we train them up to equip the next generation of Christians.":
        "Tomamos en serio el llamado y las funciones de nuestro liderazgo y de todo nuestro personal, y los capacitamos para equipar a la próxima generación de cristianos.",
    "Both booklets are free for anyone to have and use.": "Ambos folletos son gratuitos para que cualquiera los tenga y los use. Están en inglés.",
    "PDF &middot; 408 pages": "PDF · 408 páginas · en inglés",
    "Reading copy": "Copia de lectura",
    "Elder Training: a one-year Bible and doctrine study plan, page after page, for reading on a screen.":
        "Formación de ancianos: un plan de estudio de un año de Biblia y doctrina, página tras página, para leer en pantalla.",
    "Open the reading copy": "Abrir la copia de lectura",
    "PDF &middot; 102 sheets": "PDF · 102 hojas · en inglés",
    "Print booklets": "Folletos para imprimir",
    "The same plan arranged to print on both sides, fold, and staple as a reference booklet and twelve study booklets.":
        "El mismo plan dispuesto para imprimir por ambos lados, doblar y engrapar como un folleto de referencia y doce folletos de estudio.",
    "Open the print booklets": "Abrir los folletos para imprimir",
    "Required reading": "Lectura requerida",
    "Study tools": "Herramientas de estudio",
    "Stay connected": "Mantente en contacto",
    "Share your information with us.": "Comparte tu información con nosotros.",
    "Connect with us": "Conéctate",
    "Give us your contact details through our member portal, where you will also find the church calendar, groups, and giving.":
        "Danos tus datos de contacto por medio de nuestro portal de miembros, donde también encontrarás el calendario de la iglesia, los grupos y las ofrendas.",
    "Open the member portal": "Abrir el portal de miembros",
    "Bible study tools": "Herramientas de estudio bíblico",
    "Bible reader": "Lector bíblico",
    "Read Scripture, explore Greek and Hebrew, and consult historical commentaries for free.":
        "Lee la Escritura, explora el griego y el hebreo, y consulta comentarios históricos gratis.",
    "Open the Bible reader": "Abrir el lector bíblico",
    "Biblical Greek": "Griego bíblico",
    "36 open lessons covering the Greek alphabet, vowels, grammar, and guided reading. Free to use, with no account required.":
        "36 lecciones abiertas que cubren el alfabeto griego, las vocales, la gramática y la lectura guiada. De uso gratuito, sin necesidad de cuenta.",
    "Start Greek": "Comenzar griego",
    "Biblical Hebrew": "Hebreo bíblico",
    "36 open lessons covering the Hebrew alphabet, vowels, grammar, and guided reading. Free to use, with no account required.":
        "36 lecciones abiertas que cubren el alfabeto hebreo, las vocales, la gramática y la lectura guiada. De uso gratuito, sin necesidad de cuenta.",
    "Start Hebrew": "Comenzar hebreo",
    "PCA ordination prep": "Preparación para la ordenación en la PCA",
    "Free printable booklets with a 180-day plan for Bible content, Westminster study, and oral practice.":
        "Cuadernillos gratuitos para imprimir, con un plan de 180 días de contenido bíblico, estudio de Westminster y práctica oral. (En inglés.)",
    "Open the prep booklets": "Abrir los cuadernillos",
    "RTS class notes": "Apuntes de clases de RTS",
    "Gabriel&rsquo;s notes from his classes at Reformed Theological Seminary, searchable by topic or Scripture passage: Biblical Hebrew, Personal Sanctification, Church History 1, and Pastoral &amp; Theological Studies.":
        "Los apuntes de Gabriel de sus clases en Reformed Theological Seminary, con búsqueda por tema o pasaje bíblico: Hebreo Bíblico, Santificación Personal e Historia de la Iglesia 1.",
    "Open the class notes": "Abrir los apuntes",
    "A One-Year Guide to Systematic Theology.": "Una guía de un año para la teología sistemática. En inglés.",
    "The Westminster Assembly": "La Asamblea de Westminster",
    "The Confession of Faith, the Larger and Shorter Catechism, the Sum of Saving Knowledge, the Directory for Public Worship, and other associated documents.":
        "La Confesión de Fe, los Catecismos Mayor y Menor, la Suma del Conocimiento Salvador, el Directorio para el Culto Público y otros documentos relacionados. En inglés.",
    "View at Westminster Bookstore": "Ver en Westminster Bookstore",

    # ----- Contact -----
    "Contact | All Saints Presbyterian": "Contacto | All Saints Presbyterian",
    "We would be glad to hear from you.": "Nos alegraría saber de ti.",
    "Ask a question, tell us you are coming, or ask to speak with an elder.": "Haz una pregunta, avísanos que vienes, o pide hablar con un anciano.",
    "Ask a question": "Haz una pregunta",
    "Tell us you are coming": "Avísanos que vienes",
    "Ask to speak with an elder": "Pide hablar con un anciano",
    "Reach us directly": "Comunícate con nosotros",
    "Gabriel Villase&ntilde;or, Church Planter": "Gabriel Villaseñor, plantador de iglesias",
    "Gabriel Villase&ntilde;or with his family": "Gabriel Villaseñor con su familia",
    "The Lord&rsquo;s Day, 9:00 and 10:45 a.m.": "El Día del Señor, 9:00 y 10:45 a.m.",
    "at 9:00 a.m. English service at 10:45 a.m. The Historic Presbyterian Church, 405 E California St, Jacksonville, OR 97530.":
        "a las 9:00 a.m. Servicio en inglés a las 10:45 a.m. La Iglesia Presbiteriana Histórica, 405 E California St, Jacksonville, OR 97530.",
    "Send a message": "Envía un mensaje",
    "Your name": "Tu nombre",
    "Your email address": "Tu correo electrónico",
    "Your message": "Tu mensaje",
    "Send message": "Enviar mensaje",
    "Sending opens your own email app with your message ready to go.": "Al enviar se abre tu propia aplicación de correo con tu mensaje listo.",
    "Where we gather": "Dónde nos reunimos",
    "Map showing the Historic Presbyterian Church at 405 E California St, Jacksonville, Oregon":
        "Mapa que muestra la Iglesia Presbiteriana Histórica en 405 E California St, Jacksonville, Oregón",

    # ----- Page not found -----
    "Page not found | All Saints Presbyterian": "Página no encontrada | All Saints Presbyterian",
    "Page not found": "Página no encontrada",
    "This page is not here.": "Esta página no está aquí.",
    "Home": "Inicio",

    # ----- Children -----
    "Children in worship | All Saints Presbyterian": "Los niños en la adoración | All Saints Presbyterian",
    "Children are welcome here. Nursery care for ages 0&ndash;3, and children ages four and older worship alongside their families.":
        "Los niños son bienvenidos aquí. Guardería para niños de 0 a 3 años, y los niños de cuatro años en adelante adoran junto a sus familias.",
    "Children in worship.": "Los niños en la adoración.",
    "We worship together as a covenant community.": "Adoramos juntos como comunidad del pacto.",
    "The children of believers belong to the church.": "Los hijos de los creyentes pertenecen a la iglesia.",
    "Children are welcome here": "Los niños son bienvenidos aquí",
    "Nursery, ages 0&ndash;3": "Guardería, de 0 a 3 años",
    "Children in worship, ages 4+": "Los niños en la adoración, de 4 años en adelante",
    "Growing together": "Creciendo juntos",
    "Our vision": "Nuestra visión",
    "At All Saints, we believe children are a blessing from the Lord and an integral part of His covenant people. We desire to see children grow in the knowledge and love of Jesus Christ, learning to worship Him alongside the rest of His church.":
        "En All Saints creemos que los niños son una bendición del Señor y una parte integral de Su pueblo del pacto. Deseamos ver a los niños crecer en el conocimiento y el amor de Jesucristo, aprendiendo a adorarlo junto al resto de Su iglesia.",
    "We believe parents are the primary disciplers of their children, and the church is called to come alongside them in this important work. Our vision is to cultivate a church family where generations worship, grow, and serve together, and where children are welcomed not only as the future of the church, but as an important part of its life today.":
        "Creemos que los padres son los principales discipuladores de sus hijos, y que la iglesia está llamada a acompañarlos en esta importante labor. Nuestra visión es cultivar una familia de iglesia donde las generaciones adoren, crezcan y sirvan juntas, y donde los niños sean bienvenidos no solo como el futuro de la iglesia, sino como una parte importante de su vida hoy.",
    "Through the ordinary means of grace, we hope to nurture a love for Christ and His church that carries into everyday family life.":
        "Por los medios ordinarios de gracia, esperamos cultivar un amor por Cristo y por Su iglesia que se extienda a la vida diaria de la familia.",
    "Children at All Saints": "Los niños en All Saints",
    "Children are welcome here!": "¡Los niños son bienvenidos aquí!",
    "We joyfully welcome children into the life and worship of our church. We believe there is great value in children growing up worshiping alongside their parents and the broader church family. We don&rsquo;t mind the wiggles, whispers, or occasional interruptions. Children are a blessing to our congregation, and we are glad they are here!":
        "Con gozo damos la bienvenida a los niños a la vida y la adoración de nuestra iglesia. Creemos que hay un gran valor en que los niños crezcan adorando junto a sus padres y a toda la familia de la iglesia. No nos molestan los movimientos, los susurros ni las interrupciones ocasionales. Los niños son una bendición para nuestra congregación, ¡y nos alegra que estén aquí!",
    "Ages 0&ndash;3": "De 0 a 3 años",
    "Nursery": "Guardería",
    "We offer nursery care for children ages 0&ndash;3 during the worship service. Our nursery is staffed by trained, background-checked volunteers who provide a safe and loving environment for your little ones.":
        "Ofrecemos cuidado de guardería para niños de 0 a 3 años durante el servicio de adoración. Nuestra guardería es atendida por voluntarios capacitados y con verificación de antecedentes, que brindan un ambiente seguro y amoroso para tus pequeños.",
    "Ages 4+": "De 4 años en adelante",
    "Children ages four and older are invited to participate in the worship service alongside their families. We provide children&rsquo;s worship bulletins and activity sheets to help them engage with the service.":
        "Los niños de cuatro años en adelante están invitados a participar en el servicio de adoración junto a sus familias. Proveemos boletines de adoración para niños y hojas de actividades para ayudarlos a participar en el servicio.",
    "We believe children learn to worship by worshiping. As they hear Scripture, sing, pray, and listen to God&rsquo;s Word, they become familiar with the rhythms and richness of corporate worship.":
        "Creemos que los niños aprenden a adorar adorando. Al oír la Escritura, cantar, orar y escuchar la Palabra de Dios, se familiarizan con los ritmos y la riqueza de la adoración congregacional.",
    "As our church grows, we hope to expand our children&rsquo;s ministry with additional classes and discipleship opportunities. In these early years of our church plant, our primary offering will be nursery care for ages 0&ndash;3, with older children joining their families in worship.":
        "A medida que nuestra iglesia crezca, esperamos ampliar nuestro ministerio de niños con más clases y oportunidades de discipulado. En estos primeros años de nuestra plantación, nuestra oferta principal será la guardería para niños de 0 a 3 años, mientras los niños mayores acompañan a sus familias en la adoración.",
    "We pray that Sunday worship will be a launching pad for conversations at home throughout the week, equipping parents to disciple their children in the faith.":
        "Oramos para que la adoración del domingo sea un punto de partida para conversaciones en casa durante la semana, equipando a los padres para discipular a sus hijos en la fe.",
    "Questions parents ask": "Preguntas que hacen los padres",
    "Why are children in the service?": "¿Por qué están los niños en el servicio?",
    "God&rsquo;s promise is &ldquo;for you and for your children,&rdquo; so they are in the room when he speaks to his people.":
        "La promesa de Dios es «para ustedes y para sus hijos», así que ellos están presentes cuando Él habla a su pueblo.",
    "The whole church": "Toda la iglesia",
    "Who is welcome?": "¿Quién es bienvenido?",
    "We come from a church with a history of loving everyone in the covenant community.": "Venimos de una iglesia con una historia de amar a todos en la comunidad del pacto.",
    "That includes families with children and people with disabilities. We are working on remodeling our historic building to be fully accessible for all.":
        "Eso incluye a las familias con niños y a las personas con discapacidades. Estamos trabajando en remodelar nuestro edificio histórico para que sea plenamente accesible para todos.",
    "Teaching": "Enseñanza",
    "How are children taught the faith?": "¿Cómo se les enseña la fe a los niños?",
    "We will use the Children&rsquo;s Catechism.": "Usaremos el Catecismo para Niños.",

    # ----- History -----
    "History | All Saints Presbyterian": "Historia | All Saints Presbyterian",
    "From Moses Williams and the first worship in 1857 to All Saints in 2027: the story of the Historic Presbyterian Church of Jacksonville.":
        "Desde Moses Williams y el primer culto en 1857 hasta All Saints en 2027: la historia de la Iglesia Presbiteriana Histórica de Jacksonville.",
    "A church is planted": "Se planta una iglesia",
    "In the autumn of 1857 a handful of believers in a gold-rush town called the Rev. Moses Williams to plant a church. They first gathered for worship on November 22 of that year.":
        "En el otoño de 1857, un puñado de creyentes en un pueblo de la fiebre del oro llamó al reverendo Moses Williams para plantar una iglesia. Se reunieron por primera vez para adorar el 22 de noviembre de ese año.",
    "Williams had reached the Rogue River Valley on October 31, a missionary preacher travelling through the mining camps of northern California and southern Oregon. In Jacksonville he found a small group of Presbyterians gathered by William Hoffman and his family. On November 22 he organized the congregation in the Hoffman home, and Hoffman and Samuel Van Dyke were chosen as its first ruling elders.":
        "Williams había llegado al Valle del río Rogue el 31 de octubre, como predicador misionero que recorría los campamentos mineros del norte de California y el sur de Oregón. En Jacksonville encontró un pequeño grupo de presbiterianos reunido por William Hoffman y su familia. El 22 de noviembre organizó la congregación en la casa de los Hoffman, y Hoffman y Samuel Van Dyke fueron elegidos como sus primeros ancianos gobernantes.",
    "He left again soon after, as travelling missionaries did. Hoffman kept the little church praying and wrote to him again and again, asking him to come back. In September 1858 Williams returned with his new wife, Amelia, and stayed for the rest of his life.":
        "Poco después volvió a partir, como lo hacían los misioneros itinerantes. Hoffman mantuvo a la pequeña iglesia en oración y le escribió una y otra vez, pidiéndole que regresara. En septiembre de 1858 Williams volvió con su nueva esposa, Amelia, y se quedó por el resto de su vida.",
    "Father Williams": "El «Padre Williams»",
    "Williams was born in Washington County, Pennsylvania, in 1811, and grew up working his father&rsquo;s farm and mill. He graduated from Princeton Theological Seminary in 1849 and served a church in Pennsylvania. In 1853 he sailed around Cape Horn to Valpara&iacute;so, Chile, where he opened a school and taught for three years, until his health gave way.":
        "Williams nació en el condado de Washington, Pensilvania, en 1811, y creció trabajando en la granja y el molino de su padre. Se graduó del Seminario Teológico de Princeton en 1849 y sirvió a una iglesia en Pensilvania. En 1853 navegó rodeando el Cabo de Hornos hasta Valparaíso, Chile, donde abrió una escuela y enseñó durante tres años, hasta que su salud decayó.",
    "In the Rogue Valley he preached wherever people would gather: in schoolhouses, in homes, and in Jacksonville&rsquo;s Methodist meeting house. He rode to Ashland on horseback, visiting families along the road on the way there and again on the way home. He called on households of every faith and of none. He also served two terms as Jackson County&rsquo;s school superintendent.":
        "En el Valle del Rogue predicó dondequiera que la gente se reuniera: en escuelas, en casas y en el templo metodista de Jacksonville. Iba a Ashland a caballo, visitando a las familias a lo largo del camino a la ida y de nuevo al regreso. Visitaba hogares de toda fe y de ninguna. También sirvió dos períodos como superintendente de escuelas del condado de Jackson.",
    "People came to call him Father Williams. He died in December 1897 and is buried in the Jacksonville Cemetery. He is remembered as the father of Presbyterianism in Oregon.":
        "La gente llegó a llamarlo «Padre Williams». Murió en diciembre de 1897 y está sepultado en el cementerio de Jacksonville. Se le recuerda como el padre del presbiterianismo en Oregón.",
    "Across the valley, year by year": "Por todo el valle, año por año",
    "Across the valley": "Por todo el valle",
    "The congregation is organized in the Hoffman home on November 22.": "La congregación se organiza en la casa de los Hoffman el 22 de noviembre.",
    "A church building is dedicated on June 4, the first Presbyterian church building in southern Oregon. Williams said of it, &ldquo;we owe no man anything but the debt of gratitude.&rdquo;":
        "El 4 de junio se dedica un templo, el primer templo presbiteriano en el sur de Oregón. Williams dijo de él: «no le debemos nada a nadie, sino la deuda de la gratitud».",
    "Williams had preached his first sermon in Ashland in 1858. Seventeen years later the congregation there had grown enough to establish a church of its own.":
        "Williams había predicado su primer sermón en Ashland en 1858. Diecisiete años después, la congregación de allí había crecido lo suficiente para establecer su propia iglesia.",
    "The sanctuary": "El santuario",
    "The Jacksonville congregation dedicates a sanctuary of its own on California Street on December 4.":
        "La congregación de Jacksonville dedica su propio santuario en la calle California el 4 de diciembre.",
    "After preaching on Sunday afternoons in a store building in the new town, Williams organizes the Medford Presbyterian Church on March 29.":
        "Después de predicar los domingos por la tarde en un local comercial del nuevo pueblo, Williams organiza la Iglesia Presbiteriana de Medford el 29 de marzo.",
    "The small towns": "Los pueblos pequeños",
    "In his late seventies, Williams begins regular services in Central Point and Gold Hill, and keeps preaching in Eagle Point.":
        "Ya cerca de los ochenta años, Williams comienza servicios regulares en Central Point y Gold Hill, y sigue predicando en Eagle Point.",
    "The sanctuary and its glass": "El santuario y sus vitrales",
    "For more than twenty years the Jacksonville congregation had no building of its own and met in the Methodist church. In 1879 it bought two lots on California Street. Raising the money became a project for the whole town: there was a strawberry festival, there were concerts and plays, and the Catholic owner of the U.S. Hotel gave an ice cream festival for the building fund.":
        "Durante más de veinte años la congregación de Jacksonville no tuvo edificio propio y se reunió en la iglesia metodista. En 1879 compró dos lotes en la calle California. Reunir el dinero se volvió un proyecto de todo el pueblo: hubo un festival de fresas, hubo conciertos y obras de teatro, y la dueña católica del U.S. Hotel ofreció un festival de helados para el fondo de construcción.",
    "The church was dedicated on December 4, 1881. Father Williams stood and told its history from the beginning.":
        "La iglesia fue dedicada el 4 de diciembre de 1881. El «Padre Williams» se puso de pie y contó su historia desde el principio.",
    "Cornelius Beekman, a leader in the town, procured the church bell and the painted glass windows from the port of San Francisco. The glass had been made in Italy and had travelled around Cape Horn. It is still here, and so is the gospel it was built to shelter.":
        "Cornelius Beekman, un líder del pueblo, consiguió la campana de la iglesia y los vitrales pintados en el puerto de San Francisco. Los vitrales habían sido hechos en Italia y habían viajado rodeando el Cabo de Hornos. Siguen aquí, y también el evangelio que este edificio fue construido para albergar.",
    "The years between": "Los años intermedios",
    "The town&rsquo;s fortunes turned soon after. By 1884 only twelve members remained, after many had moved their membership to the churches in Ashland and Phoenix, and the new Medford church drew away more the next year.":
        "Poco después cambió la suerte del pueblo. Para 1884 solo quedaban doce miembros, después de que muchos trasladaran su membresía a las iglesias de Ashland y Phoenix, y al año siguiente la nueva iglesia de Medford atrajo a más.",
    "The congregation did not close. Jacksonville Presbyterian Church describes itself as the longest-continuing church in southern Oregon. In 2006 it moved to a new campus on Middle Street, and the Historic Church still stands on California Street.":
        "La congregación no cerró. Jacksonville Presbyterian Church se describe a sí misma como la iglesia de más larga continuidad en el sur de Oregón. En 2006 se mudó a un nuevo campus en la calle Middle, y la Iglesia Histórica sigue en pie en la calle California.",
    "Providence": "Providencia",
    "Westminster Confession of Faith 5.1": "Confesión de Fe de Westminster 5.1",
    "Of providence": "De la providencia",
    "God the great Creator of all things doth uphold, direct, dispose, and govern all creatures, actions, and things, from the greatest even to the least, by his most wise and holy providence, according to his infallible foreknowledge, and the free and immutable counsel of his own will, to the praise of the glory of his wisdom, power, justice, goodness, and mercy.":
        "Dios, el gran Creador de todas las cosas, sostiene, dirige, dispone y gobierna a todas las criaturas, acciones y cosas, desde la más grande hasta la más pequeña, por su sapientísima y santa providencia, conforme a su presciencia infalible y al libre e inmutable consejo de su propia voluntad, para alabanza de la gloria de su sabiduría, poder, justicia, bondad y misericordia.",
    "We do not believe the story of this church is an accident. God governs all things, from the greatest even to the least, and when we set the beginning of this church beside the beginning of All Saints, we see his hand in both.":
        "No creemos que la historia de esta iglesia sea un accidente. Dios gobierna todas las cosas, desde la más grande hasta la más pequeña, y cuando ponemos el comienzo de esta iglesia junto al comienzo de All Saints, vemos su mano en ambos.",
    "Moses Allen Williams was a Spanish-speaking American who came to Jacksonville from Napa, California, to plant a Presbyterian church. He was boldly and unapologetically Presbyterian, and he planted so many churches that he is remembered as the father of Presbyterianism in Oregon. When his work was done, the Rev. Augustus R. Bickenbach took it up after him.":
        "Moses Allen Williams fue un estadounidense de habla hispana que llegó a Jacksonville desde Napa, California, para plantar una iglesia presbiteriana. Fue presbiteriano con valentía y sin disculparse por ello, y plantó tantas iglesias que se le recuerda como el padre del presbiterianismo en Oregón. Cuando terminó su obra, el Rev. Augustus R. Bickenbach la continuó después de él.",
    "For more than 150 years after that, no church was planted from Jacksonville. Then, about five years ago, under the Rev. Dr. Dustin Jernigan, Jacksonville Presbyterian Church began to pray for a church plant. In the second year of that prayer a man was called to plant it: Gabriel John Villase&ntilde;or, a Spanish-speaking American from the Napa Valley, and unapologetically Presbyterian.":
        "Durante más de 150 años después de eso, no se plantó ninguna iglesia desde Jacksonville. Luego, hace unos cinco años, bajo el Rev. Dr. Dustin Jernigan, Jacksonville Presbyterian Church comenzó a orar por la plantación de una iglesia. En el segundo año de esa oración un hombre fue llamado a plantarla: Gabriel John Villaseñor, un estadounidense de habla hispana del Valle de Napa, presbiteriano sin disculparse por ello.",
    "He has a son named Augustus, and he prays that Augustus may one day take up the work after him. The work is the one Williams began: to plant churches across the Rogue Valley again, beginning with All Saints Presbyterian in the Historic Church.":
        "Tiene un hijo llamado Augustus, y ora para que Augustus continúe algún día la obra después de él. La obra es la misma que Williams comenzó: volver a plantar iglesias por todo el Valle del Rogue, comenzando con All Saints Presbyterian en la Iglesia Histórica.",
    "None of this was arranged by us. We tell it to the praise of the God who arranged it.":
        "Nada de esto lo dispusimos nosotros. Lo contamos para alabanza del Dios que lo dispuso.",
    "All Saints is a bilingual, confessional Presbyterian church gathered around Word, Sacraments, and Prayer, sharing the Lord&rsquo;s Table and a meal every Lord&rsquo;s Day, and raised up to plant churches in Southern Oregon.":
        "All Saints es una iglesia presbiteriana bilingüe y confesional, reunida en torno a la Palabra, los Sacramentos y la Oración, que comparte la Mesa del Señor y una comida cada Día del Señor, y que ha sido levantada para plantar iglesias en el sur de Oregón.",
    "All Saints is a daughter church of Jacksonville Presbyterian Church, and we are working on becoming a mission church of the Presbyterian Church in America. We have nothing new to offer. We gather where they gathered, to hear the same Word, receive the same sacraments, and pray to the same Lord.":
        "All Saints es una iglesia hija de Jacksonville Presbyterian Church, y estamos trabajando para llegar a ser una iglesia misión de la Iglesia Presbiteriana en América (PCA). No tenemos nada nuevo que ofrecer. Nos reunimos donde ellos se reunieron, para oír la misma Palabra, recibir los mismos sacramentos y orar al mismo Señor.",
    "We ended up at the Historic Church as part of the church planting plan to revitalize the churches in the Rogue Valley that our previous pastor, Moses Williams, built.":
        "Llegamos a la Iglesia Histórica como parte del plan de plantación de iglesias para revitalizar las iglesias del Valle del Rogue que edificó nuestro antiguo pastor, Moses Williams.",
    "Our field is the whole Rogue Valley. Jacksonville is where we meet on the Lord&rsquo;s Day. Our prayer is that All Saints would help plant ten churches in Southern Oregon.":
        "Nuestro campo es todo el Valle del Rogue. Jacksonville es donde nos reunimos en el Día del Señor. Nuestra oración es que All Saints ayude a plantar diez iglesias en el sur de Oregón.",
    "The dates and details on this page follow Jacksonville Presbyterian Church&rsquo;s own account of its history, and Raymond Lewis, &ldquo;Moses Allen Williams, Father of Presbyterianism in Southern Oregon,&rdquo;":
        "Las fechas y los detalles de esta página siguen el relato de la propia Jacksonville Presbyterian Church sobre su historia, y a Raymond Lewis, «Moses Allen Williams, Father of Presbyterianism in Southern Oregon»,",
    "(Southern Oregon Historical Society), March/April 1989.": "(Southern Oregon Historical Society), marzo/abril de 1989.",
}

# Wording that is right in both languages and needs no Spanish line.
KEEP = {
    "All Saints Presbyterian | Jacksonville, Oregon", "All Saints Presbyterian", "Servicio en espa&ntilde;ol", "servicio en espa&ntilde;ol",
    ", 9:00 a.m.", "405 E California St", "Jacksonville, OR 97530", "oregonallsaintschurch.org", "Jacksonville Presbyterian Church",
    "Servicio en espa&ntilde;ol 9:00 a.m.", "Servicio en espa&ntilde;ol, 9:00 a.m.", "405 E California St, Jacksonville", "405 E California Street.",
    "Gabriel Villase&ntilde;or", "Rylee Rapp", "Head in the Scripts", "Abel Swindler", "gabriel@oregonallsaintschurch.org", "rylee@oregonallsaintschurch.org", "II", "III", "Jacksonville", "Phoenix", "Ashland", "Medford",
    "Table Rock Sentinel", "English", "Espa&ntilde;ol", "Kevin DeYoung", "Daily Doctrine", "The Westminster Confession", "Letra decorada P", "Letra decorada O",
    "Facebook", "Instagram", "YouTube",
}

# Whole pieces of a page that have to change together (word order differs, or a letter and its drawing change).
# Each is (English exactly as built, Spanish). "block" pieces are whole runs of text and tags.
RAW_BLOCK = [
    ('Every Lord&rsquo;s Day, which is Sunday. <span lang="es">Servicio en espa&ntilde;ol</span> is at 9:00 a.m. The English service is at 10:45 a.m.; it runs roughly one hour, and it is printed in full, so you can follow every part of it.',
     'Cada Día del Señor, que es el domingo. El servicio en español es a las 9:00 a.m. El servicio en inglés es a las 10:45 a.m.; dura aproximadamente una hora y está impreso por completo, para que puedas seguir cada parte.'),
    # The link back to the English side takes the place of the link to the Spanish side.
    ('<a href="espanol/home.html" lang="es" hreflang="es">Espa&ntilde;ol</a>', '<a href="../index.html" lang="en" hreflang="en">English</a>'),
]
# Pieces that begin inside a tag: the three decorated letters, W S P in English, P S O in Spanish.
RAW_PLAIN = [
    ('aria-label="Decorated letter W"><use href="#block"/><text x="50" y="74" text-anchor="middle" font-size="66" fill="#F4EEDF" stroke="#0B3028" stroke-width="5" paint-order="stroke">W</text>',
     'aria-label="Letra decorada P"><use href="#block"/><text x="50" y="76" text-anchor="middle" font-size="78" fill="#F4EEDF" stroke="#0B3028" stroke-width="5" paint-order="stroke">P</text>'),
    ('aria-label="Decorated letter P"><use href="#block"/><text x="50" y="76" text-anchor="middle" font-size="78" fill="#F4EEDF" stroke="#0B3028" stroke-width="5" paint-order="stroke">P</text>',
     'aria-label="Letra decorada O"><use href="#block"/><text x="50" y="76" text-anchor="middle" font-size="78" fill="#F4EEDF" stroke="#0B3028" stroke-width="5" paint-order="stroke">O</text>'),
]

# ---------------------------------------------------------------------------------------------------
# The machinery
# ---------------------------------------------------------------------------------------------------
VALUES = set(STRINGS.values())
OPEN, CLOSE = '<!--es-->', '<!--/es-->'
_PIECES = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', re.S)
_ATTR = re.compile(r'\b(alt|aria-label|data-note|title)="([^"]+)"')
_DROPCAP = re.compile(r'aria-label="(\w)"(><use href="#block"/><text[^>]*>)\1(</text></svg>)(\S[^<]*)')
_LOCAL_FILE = re.compile(r'\b(src|href)="(?!https?:|mailto:|tel:|#|\.\./|/)([^"]+\.(?:svg|jpg|jpeg|png|ico|css|js|webmanifest|pdf)(?:\?[^"]*)?)"')

missing = []  # English wording met while building that has no Spanish line yet


def _wordy(text):
    """True when the text holds real words (not just numbers, punctuation or one letter)."""
    plain = re.sub(r'&[a-zA-Z]+;', '', text)
    return len(plain) > 1 and re.search(r'[A-Za-z]{2}', plain) is not None


def tr(text):
    """Spanish for one piece of wording, or the English unchanged (and noted) when there is none."""
    if text is None:
        return None
    key = text.strip()
    if key in STRINGS:
        return text.replace(key, STRINGS[key])
    if _wordy(key) and key not in KEEP and key not in VALUES:
        missing.append(key)
    return text


def _dropcap(m):
    """A paragraph that opens with a decorated capital: translate the sentence, then redraw its first letter."""
    letter, head, tail, rest = m.group(1), m.group(2), m.group(3), m.group(4)
    english = (letter + rest).strip()
    spanish = STRINGS.get(english)
    if spanish is None:
        missing.append(english)
        return m.group(0)
    return 'aria-label="%s"%s%s%s%s%s%s' % (spanish[0], head, spanish[0], tail, OPEN, spanish[1:], CLOSE)


def translate(page):
    """A finished English page, turned into its Spanish page."""
    for english, spanish in RAW_BLOCK:
        page = page.replace(english, OPEN + spanish + CLOSE)
    for english, spanish in RAW_PLAIN:
        page = page.replace(english, spanish)
    page = _DROPCAP.sub(_dropcap, page)

    out, inside = [], False
    for piece in _PIECES.split(page):
        if piece == OPEN:
            inside = True
        elif piece == CLOSE:
            inside = False
        elif piece.startswith('<!--') or piece.startswith('<script') or piece.startswith('<style'):
            out.append(piece)
        elif piece.startswith('<'):
            out.append(piece if inside else _ATTR.sub(lambda m: '%s="%s"' % (m.group(1), tr(m.group(2))), piece))
        else:
            out.append(piece if inside else tr(piece))
    page = ''.join(out)

    # The Spanish pages live one folder down, so files they share with the English side are one folder up.
    page = _LOCAL_FILE.sub(lambda m: '%s="../%s"' % (m.group(1), m.group(2)), page)
    page = page.replace('href="index.html"', 'href="home.html"')
    page = page.replace('<html lang="en"', '<html lang="es"', 1)
    return page
