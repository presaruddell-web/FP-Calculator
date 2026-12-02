document.addEventListener("DOMContentLoaded", () => {

    const sel1 = document.getElementById("sel-1");
    const sel2 = document.getElementById("sel-2");
    const in1 = document.getElementById("in-1");
    const in2 = document.getElementById("in-2");
    const op = document.getElementById("op-sel");
    const calcButton = document.getElementById("calc-btn");

    const errMsg = document.getElementById("err-msg");
    const semRes = document.getElementById("sem-result");
    const floatRes = document.getElementById("fp-result");
    const hexRes = document.getElementById("hex-result");

    function toggleIn(){
        const isNone = sel2.value === "None";
        in2.disabled = isNone;
        op.disabled = isNone;
        if(isNone){in2.value = ""};
    }

    async function calculate(){
        errMsg.hidden = true;
        try{
            const response = await fetch("/calculate", {
                method: "POST",
                body: JSON.stringify({
                    type1: sel1.value,
                    val1: in1.value,
                    type2: sel2.value,
                    val2: in2.value,
                    op: op.value,
                }),
            });

            const dat = await response.json();

            if(!response.ok || !dat.ok){
                errMsg.textContent = dat.error || "An Error has Occured!!!"
                errMsg.hidden = false;
                return;
            }

            semRes.textContent = dat.sem;
            floatRes.textContent = dat.fp;
            hexRes.textContent = dat.hex;

        } catch (err) {
            errMsg.textContent = "Couldn't connect to server.py";
            errMsg.hidden = false;
        }
    }
        
    

    toggleIn();

    sel2.addEventListener("change", toggleIn);

    calcButton.addEventListener("click", calculate);

});
