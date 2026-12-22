import {PortadaFinal,PortadaPovFinal,FINALES,PortadaRyuB,PortadaGlobosB,PortadaPovB,PortadaRyu,PortadaGlobos,PortadaPov,PortadaRyuGuia,PortadaPovGuia} from './PortadasPrueba';
import {TipoActual,TipoCine,TipoTech,TipoPropia,TipoEditorial} from './Tipos';
import {OjoReel,OJO_DUR} from './OjoDemo';
import {TrMatchCut,TrWhipPan,TrCortina,TrJCut,DocReel,REEL,DUR_T,FPS_T} from './Transiciones';
import {Still} from 'remotion';import {DocGancho,DocEscala,DocMapa,DocTiempo} from './EstiloDoc';
import {Curiosidad, CuriosidadPortada, durCur, FPS as FPS_CUR} from './Curiosidad';
import React from 'react';import {Composition} from 'remotion';
import {SinDormir} from './SinDormir';import D from './sin-dormir.json';
import {PruebaMillones} from './pruebas/PruebaMillones';
import {PruebaPompeya} from './pruebas/Pompeya';
import {AgujerosSVG, AgujerosPortada} from './AgujerosSVG';import AJ from './agujeros.json';
import {DanakilSVG, DanakilPortada} from './DanakilSVG';import {DanakilTres} from './DanakilTres';import {PruebaTres} from './PruebaTres';import {SurtseyTres, SurtseyPortada} from './SurtseyTres';import SU from './surtsey.json';import {FantasmaTres, FantasmaPortada} from './FantasmaTres';import {CapgrasToon, CapgrasPortada} from './CapgrasToon';import CG from './capgras.json';import FA from './fantasma.json';import {HackeoComic, HackeoPortada} from './HackeoComic';import HK from './hackeo.json';import {GatoBlender, GatoPortada} from './GatoBlender';import {EnterradoBlender, EnterradoPortada} from './EnterradoBlender';import EN from './enterrado1.json';import {EnterradoBlender2, EnterradoPortada2} from './EnterradoBlender2';import EN2 from './enterrado2.json';import {EnterradoBlender3, EnterradoPortada3} from './EnterradoBlender3';import EN3 from './enterrado3.json';import {EnterradoBlender4, EnterradoPortada4} from './EnterradoBlender4';import EN4 from './enterrado4.json';import {EnterradoBlender5, EnterradoPortada5} from './EnterradoBlender5';import EN5 from './enterrado5.json';import {Casa1, CasaPortada1} from './Casa1';import CA1 from './casa1.json';import {Casa2, CasaPortada2, FPS2} from './Casa2';import CA2 from './casa2.json';import {Casa3a, CasaPortada3a, FPS3} from './Casa3a';import CA3A from './casa3a.json';import {Ascensor, AscensorPortada, FPSA, durAsc} from './Ascensor';import {Traductor, TraductorPortada, FPST, durTrad} from './Traductor';import {Traductor2, DUR2 as DURT2} from './Traductor2';import {Traductor3, DUR3T} from './Traductor3';import {Maqueta20} from './Maqueta20';import {Demo20} from './Demo20';import {Demo20b} from './Demo20b';import {Demo20c} from './Demo20c';import {Intro20} from './Intro20';import {Datos20, DUR20} from './Datos20';import {Corte20, CORTES, durCorte} from './Corte20';import {Portada20} from './Portada20';import {HalifaxPrueba} from './HalifaxPrueba';import {Halifax, HalifaxPortada} from './Halifax';import HX from './halifax.json';import {Centralia, CentraliaPortada} from './Centralia';import {Datos20_2K} from './Datos20_2K';import {SyncPrueba} from './SyncPrueba';import CEN from './centralia.json';import {Arbol, ArbolPortada} from './Arbol';import ARB from './arbol.json';import GT from './gato.json';import DK from './danakil.json';
import {Inventos35, DUR35} from './Inventos35';import {Portada35} from './Portada35';
import {PortadaCorte20, PORTADAS_CORTE, PORTADAS_CORTE35} from './PortadaCorte20';
import {Corte35, CORTES as CORTES35, durCorte35} from './Corte35';
import {Prueba35, DUR_PRUEBA35} from './Prueba35';
import {Edicion35, DUR_EDICION35} from './Edicion35';
import {Edicion35_2K} from './Edicion35_2K';
import {Edicion35_4K} from './Edicion35_4K';
import {Short35, CORTES35N, durShort35} from './Short35';
import {Inventos35_2K} from './Inventos35_2K';
import {PruebaSegundo} from './pruebas/PruebaSegundo';
import {PruebaArboles} from './pruebas/PruebaArboles';
import {PruebaFlamencos} from './pruebas/PruebaFlamencos';
import {PruebaNeutrones} from './pruebas/PruebaNeutrones';
import {PruebaCleopatra} from './pruebas/PruebaCleopatra';
import {Demo10Cuerpo} from './demos/Demo10Cuerpo';
import {Demo9Miedo} from './demos/Demo9Miedo';
import {Demo8Records} from './demos/Demo8Records';
import {Demo7Comida} from './demos/Demo7Comida';
import {Demo6Tecno} from './demos/Demo6Tecno';
import {Demo5Mente} from './demos/Demo5Mente';
import {Demo4Animales} from './demos/Demo4Animales';
import {Demo3QuePasaria} from './demos/Demo3QuePasaria';
import {Demo2Espacio} from './demos/Demo2Espacio';
import {Demo1Historia} from './demos/Demo1Historia';
import {Bostezo} from './Bostezo';import {BostezoSVG} from './BostezoSVG';import {SolSVG} from './SolSVG';import {AguaSVG} from './AguaSVG';import {MosquitosSVG} from './MosquitosSVG';import {BaileSVG} from './BaileSVG';import {CelesteSVG} from './CelesteSVG';import {WowSVG} from './WowSVG';import {PataSVG} from './PataSVG';import PA from './pata.json';import WO from './wow.json';import {MovilNocheSVG} from './MovilNocheSVG';import {AbejasPizarra} from './AbejasPizarra';import {AbejasTexto} from './AbejasTexto';import {AbejasPapel} from './AbejasPapel';import {AbejasTres} from './AbejasTres';import AB from './abejas.json';import MN from './movilnoche.json';import CE from './celeste.json';import BA from './baile.json';import MQ from './mosquitos.json';import AG from './agua.json';import SO from './sol.json';import B from './bostezo.json';
export const Root:React.FC=()=><>
<Composition id="SinDormir" component={SinDormir} durationInFrames={Math.ceil(D.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="Bostezo" component={Bostezo} durationInFrames={Math.ceil(B.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="BostezoSVG" component={BostezoSVG} durationInFrames={Math.ceil(B.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="SolSVG" component={SolSVG} durationInFrames={Math.ceil(SO.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AguaSVG" component={AguaSVG} durationInFrames={Math.ceil(AG.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="MosquitosSVG" component={MosquitosSVG} durationInFrames={Math.ceil(MQ.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="BaileSVG" component={BaileSVG} durationInFrames={Math.ceil(BA.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="PataSVG" component={PataSVG} durationInFrames={Math.ceil(PA.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AgujerosSVG" component={AgujerosSVG} durationInFrames={Math.ceil(AJ.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="DanakilPortada" component={DanakilPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="AgujerosPortada" component={AgujerosPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="DanakilSVG" component={DanakilSVG} durationInFrames={Math.ceil(DK.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="DanakilTres" component={DanakilTres} durationInFrames={300} fps={30} width={1080} height={1920}/>
<Composition id="PruebaTres" component={PruebaTres} durationInFrames={300} fps={30} width={1080} height={1920}/>
<Composition id="SurtseyTres" component={SurtseyTres} durationInFrames={Math.ceil(SU.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="FantasmaTres" component={FantasmaTres} durationInFrames={Math.ceil(FA.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="CapgrasToon" component={CapgrasToon} durationInFrames={Math.ceil(CG.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="CapgrasPortada" component={CapgrasPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="HackeoComic" component={HackeoComic} durationInFrames={Math.ceil(HK.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="HackeoPortada" component={HackeoPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="GatoBlender" component={GatoBlender} durationInFrames={Math.ceil(GT.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoBlender" component={EnterradoBlender} durationInFrames={Math.ceil(EN.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoPortada" component={EnterradoPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoBlender2" component={EnterradoBlender2} durationInFrames={Math.ceil(EN2.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoPortada2" component={EnterradoPortada2} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoBlender3" component={EnterradoBlender3} durationInFrames={Math.ceil(EN3.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoPortada3" component={EnterradoPortada3} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoBlender4" component={EnterradoBlender4} durationInFrames={Math.ceil(EN4.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="HalifaxPrueba" component={HalifaxPrueba} durationInFrames={450} fps={30} width={1080} height={1920}/>
<Composition id="Halifax" component={Halifax} durationInFrames={Math.ceil(HX.total * 30)} fps={30} width={1080} height={1920}/>
<Composition id="SyncPrueba" component={SyncPrueba} durationInFrames={Math.ceil(CEN.total * 30)} fps={30} width={1080} height={1920}/>
<Composition id="Centralia" component={Centralia} durationInFrames={Math.ceil(CEN.total * 30)} fps={30} width={1080} height={1920}/>
<Composition id="Kodak" component={() => <Curiosidad n="kodak" />} durationInFrames={durCur("kodak")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="KodakPortada" component={() => <CuriosidadPortada n="kodak" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Kongo" component={() => <Curiosidad n="kongo" />} durationInFrames={durCur("kongo")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="KongoPortada" component={() => <CuriosidadPortada n="kongo" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Mattoon" component={() => <Curiosidad n="mattoon" />} durationInFrames={durCur("mattoon")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="MattoonPortada" component={() => <CuriosidadPortada n="mattoon" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Bitcoin" component={() => <Curiosidad n="bitcoin" />} durationInFrames={durCur("bitcoin")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="BitcoinPortada" component={() => <CuriosidadPortada n="bitcoin" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Ryugyong" component={() => <Curiosidad n="ryugyong" />} durationInFrames={durCur("ryugyong")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="RyugyongPortada" component={() => <CuriosidadPortada n="ryugyong" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Balloonfest" component={() => <Curiosidad n="balloonfest" />} durationInFrames={durCur("balloonfest")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="BalloonfestPortada" component={() => <CuriosidadPortada n="balloonfest" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Diferencial" component={() => <Curiosidad n="diferencial" />} durationInFrames={durCur("diferencial")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="DiferencialPortada" component={() => <CuriosidadPortada n="diferencial" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Monowi" component={() => <Curiosidad n="monowi" />} durationInFrames={durCur("monowi")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="MonowiPortada" component={() => <CuriosidadPortada n="monowi" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Garbo" component={() => <Curiosidad n="garbo" />} durationInFrames={durCur("garbo")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="GarboPortada" component={() => <CuriosidadPortada n="garbo" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Luna" component={() => <Curiosidad n="luna" />} durationInFrames={durCur("luna")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="LunaPortada" component={() => <CuriosidadPortada n="luna" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Wojtek" component={() => <Curiosidad n="wojtek" />} durationInFrames={durCur("wojtek")} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="WojtekPortada" component={() => <CuriosidadPortada n="wojtek" />} durationInFrames={1} fps={FPS_CUR} width={1080} height={1920}/>
<Composition id="Arbol" component={Arbol} durationInFrames={Math.ceil(ARB.total * 30)} fps={30} width={1080} height={1920}/>
<Composition id="ArbolPortada" component={ArbolPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="CentraliaPortada" component={CentraliaPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="HalifaxPortada" component={HalifaxPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoBlender5" component={EnterradoBlender5} durationInFrames={Math.ceil(EN5.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="EnterradoPortada5" component={EnterradoPortada5} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="Casa1" component={Casa1} durationInFrames={Math.ceil(CA1.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="CasaPortada1" component={CasaPortada1} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="Casa2" component={Casa2} durationInFrames={Math.ceil(CA2.total*FPS2)} fps={FPS2} width={1080} height={1920}/>
<Composition id="CasaPortada2" component={CasaPortada2} durationInFrames={1} fps={FPS2} width={1080} height={1920}/>
<Composition id="Casa3a" component={Casa3a} durationInFrames={Math.ceil(CA3A.total*FPS3)} fps={FPS3} width={1080} height={1920}/>
<Composition id="CasaPortada3a" component={CasaPortada3a} durationInFrames={1} fps={FPS3} width={1080} height={1920}/>
<Composition id="Ascensor1" component={Ascensor} defaultProps={{id: '1', audio: ''}} durationInFrames={durAsc('1')} fps={FPSA} width={1080} height={1920}/>
<Composition id="AscensorPortada1" component={AscensorPortada} defaultProps={{id: '1'}} durationInFrames={1} fps={FPSA} width={1080} height={1920}/>
<Composition id="Ascensor2a" component={Ascensor} defaultProps={{id: '2a', audio: ''}} durationInFrames={durAsc('2a')} fps={FPSA} width={1080} height={1920}/>
<Composition id="AscensorPortada2a" component={AscensorPortada} defaultProps={{id: '2a'}} durationInFrames={1} fps={FPSA} width={1080} height={1920}/>
<Composition id="Ascensor2b" component={Ascensor} defaultProps={{id: '2b', audio: ''}} durationInFrames={durAsc('2b')} fps={FPSA} width={1080} height={1920}/>
<Composition id="AscensorPortada2b" component={AscensorPortada} defaultProps={{id: '2b'}} durationInFrames={1} fps={FPSA} width={1080} height={1920}/>
<Composition id="Ascensor3a" component={Ascensor} defaultProps={{id: '3a', audio: ''}} durationInFrames={durAsc('3a')} fps={FPSA} width={1080} height={1920}/>
<Composition id="AscensorPortada3a" component={AscensorPortada} defaultProps={{id: '3a'}} durationInFrames={1} fps={FPSA} width={1080} height={1920}/>
<Composition id="Ascensor3b" component={Ascensor} defaultProps={{id: '3b', audio: ''}} durationInFrames={durAsc('3b')} fps={FPSA} width={1080} height={1920}/>
<Composition id="AscensorPortada3b" component={AscensorPortada} defaultProps={{id: '3b'}} durationInFrames={1} fps={FPSA} width={1080} height={1920}/>
<Composition id="Traductor1" component={Traductor} defaultProps={{id: '1', audio: ''}} durationInFrames={durTrad('1')} fps={FPST} width={1080} height={1920}/>
<Composition id="Traductor2" component={Traductor2} durationInFrames={DURT2} fps={24} width={1080} height={1920}/>
<Composition id="Traductor3" component={Traductor3} durationInFrames={DUR3T} fps={24} width={1080} height={1920}/>
<Composition id="TraductorPortada1" component={TraductorPortada} defaultProps={{id: '1'}} durationInFrames={1} fps={FPST} width={1080} height={1920}/>
<Composition id="Maqueta20v0" component={Maqueta20} defaultProps={{v: 0}} durationInFrames={1} fps={30} width={1920} height={1080}/>
<Composition id="Maqueta20v1" component={Maqueta20} defaultProps={{v: 1}} durationInFrames={1} fps={30} width={1920} height={1080}/>
<Composition id="Maqueta20v2" component={Maqueta20} defaultProps={{v: 2}} durationInFrames={1} fps={30} width={1920} height={1080}/>
<Composition id="Maqueta20v3" component={Maqueta20} defaultProps={{v: 3}} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="Demo20" component={Demo20} durationInFrames={Math.round(23*30)} fps={30} width={1920} height={1080}/>
<Composition id="Demo20b" component={Demo20b} durationInFrames={Math.round(23*30)} fps={30} width={1920} height={1080}/>
<Composition id="Demo20c" component={Demo20c} durationInFrames={Math.round(26*30)} fps={30} width={1920} height={1080}/>
<Composition id="Intro20" component={Intro20} durationInFrames={Math.round(6.5*24)} fps={24} width={1920} height={1080}/>
<Composition id="Datos20" component={Datos20} durationInFrames={Math.round(DUR20*24)} fps={24} width={1920} height={1080}/>
<Composition id="Datos20-2K" component={Datos20_2K} durationInFrames={Math.round(DUR20*24)} fps={24} width={2560} height={1440}/>
<Composition id="Portada20" component={Portada20} durationInFrames={1} fps={30} width={1920} height={1080}/>
<Composition id="Inventos35" component={Inventos35} durationInFrames={Math.round(DUR35*24)} fps={24} width={1920} height={1080}/>
<Composition id="Portada35" component={Portada35} durationInFrames={1} fps={30} width={1920} height={1080}/>
{CORTES.map(c => <Composition key={c.id} id={c.id} component={Corte20} defaultProps={{ids: c.ids, titulo: c.titulo}} durationInFrames={Math.round(durCorte(c.ids)*24)} fps={24} width={1080} height={1920}/>)}
{PORTADAS_CORTE.map(c => <Composition key={c.id} id={c.id} component={PortadaCorte20} defaultProps={{esc: c.esc, l1: c.l1, l2: c.l2}} durationInFrames={1} fps={24} width={1080} height={1920}/>)}
{CORTES35.map(c => <Composition key={c.id} id={c.id} component={Corte35} defaultProps={{ids: c.ids, titulo: c.titulo}} durationInFrames={Math.round(durCorte35(c.ids)*24)} fps={24} width={1080} height={1920}/>)}
{PORTADAS_CORTE35.map(c => <Composition key={c.id} id={c.id} component={PortadaCorte20} defaultProps={{esc: c.esc, l1: c.l1, l2: c.l2}} durationInFrames={1} fps={24} width={1080} height={1920}/>)}
<Composition id="Inventos35-2K" component={Inventos35_2K} durationInFrames={Math.round(DUR35*24)} fps={24} width={2560} height={1440}/>
<Composition id="Prueba35" component={Prueba35} durationInFrames={Math.round(DUR_PRUEBA35*24)} fps={24} width={1920} height={1080}/>
<Composition id="Edicion35" component={Edicion35} durationInFrames={Math.round(DUR_EDICION35*24)} fps={24} width={1920} height={1080}/>
<Composition id="Edicion35-2K" component={Edicion35_2K} durationInFrames={Math.round(DUR_EDICION35*24)} fps={24} width={2560} height={1440}/>
<Composition id="Edicion35-4K" component={Edicion35_4K} durationInFrames={Math.round(DUR_EDICION35*24)} fps={24} width={3840} height={2160}/>
{CORTES35N.map(c => <Composition key={c.id} id={c.id} component={Short35} durationInFrames={durShort35(c.n)} fps={24} width={1080} height={1920} defaultProps={{n: c.n, titulo: c.titulo}}/>)}
<Composition id="EnterradoPortada4" component={EnterradoPortada4} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="GatoPortada" component={GatoPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="FantasmaPortada" component={FantasmaPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="SurtseyPortada" component={SurtseyPortada} durationInFrames={1} fps={30} width={1080} height={1920}/>
<Composition id="WowSVG" component={WowSVG} durationInFrames={Math.ceil(WO.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="CelesteSVG" component={CelesteSVG} durationInFrames={Math.ceil(CE.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="MovilNocheSVG" component={MovilNocheSVG} durationInFrames={Math.ceil(MN.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AbejasPizarra" component={AbejasPizarra} durationInFrames={Math.ceil(AB.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AbejasTexto" component={AbejasTexto} durationInFrames={Math.ceil(AB.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AbejasPapel" component={AbejasPapel} durationInFrames={Math.ceil(AB.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="AbejasTres" component={AbejasTres} durationInFrames={Math.ceil(AB.total*30)} fps={30} width={1080} height={1920}/>
<Composition id="Demo1Historia" component={Demo1Historia} durationInFrames={750} fps={30} width={1080} height={1920}/>
<Composition id="PruebaPompeya" component={PruebaPompeya} durationInFrames={756} fps={30} width={1080} height={1920}/>
<Composition id="PruebaMillones" component={PruebaMillones} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="PruebaSegundo" component={PruebaSegundo} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="PruebaArboles" component={PruebaArboles} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="PruebaFlamencos" component={PruebaFlamencos} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="PruebaNeutrones" component={PruebaNeutrones} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="PruebaCleopatra" component={PruebaCleopatra} durationInFrames={1188} fps={30} width={1080} height={1920}/>
<Composition id="Demo10Cuerpo" component={Demo10Cuerpo} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo9Miedo" component={Demo9Miedo} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo8Records" component={Demo8Records} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo7Comida" component={Demo7Comida} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo6Tecno" component={Demo6Tecno} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo5Mente" component={Demo5Mente} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo4Animales" component={Demo4Animales} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo3QuePasaria" component={Demo3QuePasaria} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Composition id="Demo2Espacio" component={Demo2Espacio} durationInFrames={720} fps={30} width={1080} height={1920}/>
<Still id="DocGancho" component={DocGancho} width={2560} height={1440}/>
<Still id="DocEscala" component={DocEscala} width={2560} height={1440}/>
<Still id="DocMapa" component={DocMapa} width={2560} height={1440}/>
<Still id="DocTiempo" component={DocTiempo} width={2560} height={1440}/>
<Composition id="TrMatchCut" component={TrMatchCut} durationInFrames={DUR_T} fps={FPS_T} width={2560} height={1440}/>
<Composition id="TrWhipPan" component={TrWhipPan} durationInFrames={DUR_T} fps={FPS_T} width={2560} height={1440}/>
<Composition id="TrCortina" component={TrCortina} durationInFrames={DUR_T} fps={FPS_T} width={2560} height={1440}/>
<Composition id="TrJCut" component={TrJCut} durationInFrames={DUR_T} fps={FPS_T} width={2560} height={1440}/>
<Composition id="DocReel" component={DocReel} durationInFrames={REEL} fps={FPS_T} width={2560} height={1440}/>
<Composition id="OjoReel" component={OjoReel} durationInFrames={OJO_DUR} fps={24} width={2560} height={1440}/>
<Still id="TipoActual" component={TipoActual} width={1920} height={1080}/>
<Still id="TipoCine" component={TipoCine} width={1920} height={1080}/>
<Still id="TipoTech" component={TipoTech} width={1920} height={1080}/>
<Still id="TipoPropia" component={TipoPropia} width={1920} height={1080}/>
<Still id="TipoEditorial" component={TipoEditorial} width={1920} height={1080}/>
<Still id="PortadaRyu" component={PortadaRyu} width={1080} height={1920}/>
<Still id="PortadaGlobos" component={PortadaGlobos} width={1080} height={1920}/>
<Still id="PortadaPov" component={PortadaPov} width={1080} height={1920}/>
<Still id="PortadaRyuGuia" component={PortadaRyuGuia} width={1080} height={1920}/>
<Still id="PortadaPovGuia" component={PortadaPovGuia} width={1080} height={1920}/>
<Still id="PortadaRyuB" component={PortadaRyuB} width={1080} height={1920}/>
<Still id="PortadaGlobosB" component={PortadaGlobosB} width={1080} height={1920}/>
<Still id="PortadaPovB" component={PortadaPovB} width={1080} height={1920}/>
{Object.keys(FINALES).map(k => <Still key={k} id={'PF-'+k.replace('_', '-')} component={() => <PortadaFinal id={k}/>} width={1080} height={1920}/>)}
<Still id="PF-52-traductor" component={PortadaPovFinal} width={1080} height={1920}/>
</>;
