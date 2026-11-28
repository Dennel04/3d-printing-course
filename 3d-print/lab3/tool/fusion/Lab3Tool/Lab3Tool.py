"""Run inside Autodesk Fusion. Creates a new local-design document."""

import json
from pathlib import Path
import traceback

import adsk.core
import adsk.fusion


PARTS = {
    "Flange_reference", "Adapter", "Cup_metal_envelope", "Cup_rubber_envelope",
    "C_clip_v2", "Syringe_envelope", "Tip_envelope", "Head_keepout", "LED_envelope",
    "Heat_sink_envelope", "UV_shroud_candidate", "Aperture_candidate", "XIAO_camera",
}


def find_assembly(component):
    children = {}
    for occurrence in component.occurrences:
        name = occurrence.component.name.split(":", 1)[0]
        if name in children:
            raise RuntimeError(f"Repeated STEP component name: {name}")
        children[name] = occurrence
    if PARTS <= children.keys():
        return component, {name: children[name] for name in sorted(PARTS)}
    for occurrence in component.occurrences:
        found = find_assembly(occurrence.component)
        if found:
            return found
    return None


def ground(occurrence):
    if hasattr(occurrence, "isGroundToParent"):
        occurrence.isGroundToParent = True
    else:
        occurrence.isGrounded = True


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        source = Path(__file__).resolve().parents[2] / "mg400-tool-v1.step"
        if not source.is_file():
            picker = ui.createFileDialog()
            picker.title = "Vali mg400-tool-v1.step"
            picker.filter = "STEP (*.step;*.stp)"
            if picker.showOpen() != adsk.core.DialogResults.DialogOK:
                return
            source = Path(picker.filename)
        output = ui.createFolderDialog()
        output.title = "Vali Fusioni arhiivi ja kontrolliaruande kaust"
        if output.showDialog() != adsk.core.DialogResults.DialogOK:
            return
        output = Path(output.folder)
        archive = output / "mg400-tool-v1.f3d"
        report_path = output / "fusion-interference-v1.json"
        if archive.exists() or report_path.exists():
            raise FileExistsError("Vali tühi väljundkaust")

        document = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(document.products.itemByProductType("DesignProductType"))
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        options = app.importManager.createSTEPImportOptions(str(source))
        if not app.importManager.importToTarget(options, design.rootComponent):
            raise RuntimeError("STEP-import ebaõnnestus")
        found = find_assembly(design.rootComponent)
        if not found:
            raise RuntimeError("Imporditud STEP-is puuduvad oodatud nimega komponendid")
        assembly, parts = found
        flange = parts["Flange_reference"]
        ground(flange)
        # The camera is fixed with respect to the motor housing in this pose.
        # It does not receive a rigid joint to the rotating flange.
        ground(parts["XIAO_camera"])
        for name, occurrence in parts.items():
            if name in ("Flange_reference", "XIAO_camera", "Head_keepout"):
                continue
            joint_input = assembly.asBuiltJoints.createInput(flange, occurrence, None)
            if not joint_input.setAsRigidJointMotion():
                raise RuntimeError(f"Jäika liidet ei saanud määrata: {name}")
            joint = assembly.asBuiltJoints.add(joint_input)
            if not joint:
                raise RuntimeError(f"Liide jäi loomata: {name}")
            joint.name = f"Flange__{name}"
        entities = adsk.core.ObjectCollection.create()
        for name, occurrence in parts.items():
            if name != "Head_keepout":
                entities.add(occurrence)
        check = design.createInterferenceInput(entities)
        check.areCoincidentFacesIncluded = False
        result = design.analyzeInterference(check)
        rows = []
        for i in range(result.count):
            clash = result.item(i)
            rows.append({"entity_one": clash.entityOne.name,
                         "entity_two": clash.entityTwo.name,
                         "volume_mm3": clash.interferenceBody.volume * 1000})
        parts["Head_keepout"].isLightBulbOn = False
        export = design.exportManager.createFusionArchiveExportOptions(str(archive))
        if not design.exportManager.execute(export) or not archive.is_file():
            raise RuntimeError("F3D eksport ebaõnnestus")
        report_path.write_text(json.dumps({"interferences": rows,
                                           "count": result.count}, indent=2) + "\n",
                               encoding="utf-8")
        ui.messageBox(f"F3D: {archive}\nInterferentsid: {result.count}\nAruanne: {report_path}")
    except Exception:
        ui.messageBox(traceback.format_exc())
