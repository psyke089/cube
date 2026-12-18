// Spiegelwürfel • Maße in mm. Auswahl mit openscad -D 'teil="A"' ...
teil = "offen"; // [offen,geschlossen,A,B,Test,Platte]
raster = 5;
L = 24*raster;
wand = 10;
uebergriff = 12;
spiel = 0.30;          // Abstand quer zur Wand, pro Seite
stufenspiel = 0.32;    // symmetrisch um die vertikale Rasterlinie
kopfspiel = 0.2;       // Bodenanschlag liegt außen
versatz = 1.2;         // Innenstufen überdecken die senkrechten Fugen
fase = 0.8;
feder = 1.6;
breite = 13;
nocke = 0.55;          // Überstand, nomineller Federweg = nocke - spiel
// Je Seite [Beginn, Höhe] in Rasterfeldern, umlaufend ab vorne links.
// Die Höhen an angrenzenden Ecken müssen übereinstimmen.
pfad = [
 [[0,9],[4,10],[6,12],[8,14],[10,16],[15,14],[17,12],[20,11]],
 [[0,11],[3,9],[6,7],[9,9],[14,11],[16,13],[18,15],[21,16]],
 [[0,16],[4,14],[6,12],[9,10],[14,12],[16,13],[19,11],[21,9]],
 [[0,9],[4,11],[6,13],[8,15],[13,13],[15,11],[17,9],[19,7],[21,9]]
];
rastfeld = [4,3,3,3];
d = (wand+spiel)/2;  // Außenfläche der inneren Lippe
b = wand-d;          // Innenfläche der äußeren Lippe
e = 0.01;
assert(uebergriff>2*raster+fase && spiel>0 && nocke>spiel);
assert(d+feder<wand && b>fase && stufenspiel>0);
function hoehe(s,i) = pfad[s][i][1]*raster;
function x(s,i) = i==len(pfad[s]) ? L : pfad[s][i][0]*raster;
module seite(s) {
    translate([L/2,L/2,0]) rotate([0,0,s*90]) translate([-L/2,-L/2,0]) children();
}
// Prisma entlang der lokalen X-Achse, Profil in der YZ-Ebene.
module quer(start,laenge,p) {
    translate([start,0,0]) multmatrix([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]])
        linear_extrude(laenge) polygon(p);
}
// Beide Hälften sind in Druckrichtung nach oben gestuft.
// Die höhere Wand wird an einem Sprung etwas zurückgenommen.
function grenze(s,i,a,innen) =
    i==0 || i==len(pfad[s]) ? x(s,i) :
    x(s,i)+sign(hoehe(s,i)-hoehe(s,i-1))*((a?1:-1)*stufenspiel/2-(innen?versatz:0));
module streifen(a,innen) {
    for(s=[0:3]) seite(s) {
        n=len(pfad[s]);
        assert(hoehe(s,n-1)==hoehe((s+1)%4,0));
        for(i=[0:n-1]) {
            assert(i==0 || abs(hoehe(s,i)-hoehe(s,i-1))<=2*raster);
            H=hoehe(s,i)+(innen ? uebergriff+(a?0:kopfspiel) : 0);
            u=grenze(s,i,a,innen);
            v=grenze(s,i+1,a,innen);
            if(a && innen) {
                // Umlaufende Einführfase, auch an den vier Ecken.
                intersection() {
                    translate([u,0,0]) cube([v-u,wand,H]);
                    hull() {
                        translate([d,d,0]) cube([L-2*d,L-2*d,H-fase]);
                        translate([d+fase,d+fase,H-e]) cube([L-2*(d+fase),L-2*(d+fase),e]);
                    }
                }
            } else if(!a && !innen) {
                difference() {
                    translate([u,0,H]) cube([v-u,wand,L-H]);
                    translate([b,b,0]) cube([L-2*b,L-2*b,L+e]);
                }
            } else translate([u,0,a?0:H]) cube([v-u,wand,a?H:L-H]);
        }
    }
}
// Vier von innen freigestellte Blattfedern. Die flachen An- und
// Ablauframpen erlauben Öffnen in Z ohne Werkzeug oder Verdrehen.
module rastung(modus) {
    for(s=[0:3]) seite(s) {
        i=rastfeld[s];
        c=(x(s,i)+x(s,i+1))/2;
        h=hoehe(s,i);
        z=h+uebergriff-2.6;
        assert(x(s,i+1)-x(s,i)>=breite+2*versatz+5);
        if(modus=="frei") {
            translate([c-breite/2-1.2,d+feder,h-3]) cube([breite+2.4,wand,L]);
            for(t=[-breite/2-1.2,breite/2])
                translate([c+t,d,h-3]) cube([1.2,wand,L]);
        } else if(modus=="nocke")
            quer(c-breite/2+1,breite-2,[[d+e,z-1],[d-nocke,z-0.2],
                [d-nocke,z+0.2],[d+e,z+1]]);
        else
            quer(c-breite/2,breite,[[b+e,z-1.2],[b-0.5,z-0.5],
                [b-0.5,z+0.5],[b+e,z+1.2]]);
    }
}
module schale(a) {
    difference() {
        union() {
            translate([0,0,a?0:L-wand]) cube([L,L,wand]);
            streifen(a,false);
            streifen(a,true);
            if(a) rastung("nocke");
        }
        rastung(a?"frei":"tasche");
    }
}
module druck(a) {
    if(a) schale(true);
    else translate([0,L,L]) rotate([180,0,0]) schale(false);
}
// Originalausschnitt vorne, inklusive Rastung und beider Nachbarstufen.
module test(a) {
    i=rastfeld[0];
    h=hoehe(0,i);
    start=x(0,i)-8;
    laenge=x(0,i+1)-start+8;
    unten=a?h-2*raster-5:L-h-uebergriff-5;
    translate([-start,a?0:wand+8-(L-wand),-unten])
        intersection() {
            druck(a);
            translate([start,a?0:L-wand,unten]) cube([laenge,wand,L]);
        }
}
if(teil=="A") druck(true);
else if(teil=="B") druck(false);
else if(teil=="Test") {test(true); test(false);}
else if(teil=="Platte" || teil=="offen") {
    color("Teal") druck(true);
    translate([L+14,0,0]) color("Wheat") druck(false);
} else if(teil=="geschlossen") {
    color("Teal") schale(true);
    color("Wheat") schale(false);
} else assert(false,"Unbekannte Auswahl");
